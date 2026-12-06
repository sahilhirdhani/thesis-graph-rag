from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Iterator
from dotenv import load_dotenv
from neo4j import GraphDatabase, ManagedTransaction
from tqdm import tqdm

from src.kg.schema import ExtractedKnowledgeBundle, GUIDELINE_CATALOG, SourcePassageNode

ROOT = Path(__file__).resolve().parents[2]
PASSAGES_PATH = ROOT / "data" / "processed" / "passages.jsonl"

load_dotenv(ROOT / ".env")


def get_driver():
    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD", "")
    return GraphDatabase.driver(uri, auth=(user, password))


def init_constraints(driver) -> None:
    constraints = [
        "CREATE CONSTRAINT guideline_id IF NOT EXISTS FOR (g:Guideline) REQUIRE g.guideline_id IS UNIQUE",
        "CREATE CONSTRAINT passage_id IF NOT EXISTS FOR (p:SourcePassage) REQUIRE p.passage_id IS UNIQUE",
        "CREATE CONSTRAINT rec_id IF NOT EXISTS FOR (r:Recommendation) REQUIRE r.rec_id IS UNIQUE",
        "CREATE CONSTRAINT cond_id IF NOT EXISTS FOR (c:Condition) REQUIRE c.cond_id IS UNIQUE",
        "CREATE CONSTRAINT cond_group_id IF NOT EXISTS FOR (cg:ConditionGroup) REQUIRE cg.group_id IS UNIQUE",
        "CREATE CONSTRAINT factor_id IF NOT EXISTS FOR (f:PatientFactor) REQUIRE f.factor_id IS UNIQUE",
        "CREATE CONSTRAINT evidence_id IF NOT EXISTS FOR (e:Evidence) REQUIRE e.evidence_id IS UNIQUE",
        "CREATE CONSTRAINT intervention_id IF NOT EXISTS FOR (i:Intervention) REQUIRE i.intervention_id IS UNIQUE",
    ]
    with driver.session() as session:
        for cypher in constraints:
            session.run(cypher).consume()
    print("[neo4j] schema constraints ready")


def _to_neo4j_row(node: SourcePassageNode) -> dict:
    """Flatten nested dicts/lists to Neo4j-compatible primitive properties."""
    return {
        "passage_id": node.passage_id,
        "guideline_id": node.guideline_id,
        "verbatim_text": node.verbatim_text,
        "section": node.section,
        "page_number": node.page_number,
        "source_ref": node.source_ref,
        "section_id": node.section_id or "",
        "section_path": node.section_path,
        "recommendation_id": node.recommendation_id or "",
        "parent_passage_id": node.parent_passage_id or "",
        "passage_type": node.passage_type,
        "sentence_ids": node.sentence_ids,
        "dependencies_json": json.dumps(node.dependencies, ensure_ascii=False),
        "metadata_json": json.dumps(node.metadata, ensure_ascii=False),
    }


def iter_validated_passage_batches(path: Path, batch_size: int = 200) -> Iterator[list[dict]]:
    """Stream JSONL rows, validate via Pydantic SourcePassageNode, and yield batches."""
    batch: list[dict] = []
    with path.open("r", encoding="utf-8") as f:
        for line_num, raw in enumerate(f, start=1):
            raw = raw.strip()
            if not raw:
                continue
            node = SourcePassageNode(**json.loads(raw))
            if not node.passage_id.strip() or not node.guideline_id.strip():
                raise ValueError(f"Line {line_num}: empty passage_id or guideline_id")
            batch.append(_to_neo4j_row(node))
            if len(batch) >= batch_size:
                yield batch
                batch = []
    if batch:
        yield batch


def _upsert_guidelines_tx(tx: ManagedTransaction, rows: list[dict]) -> None:
    tx.run(
        """
        UNWIND $rows AS row
        MERGE (g:Guideline {guideline_id: row.guideline_id})
        SET g.organization = row.organization,
            g.title = row.title,
            g.version = row.version,
            g.effective_date = row.effective_date,
            g.jurisdiction = row.jurisdiction,
            g.care_setting = row.care_setting,
            g.source_file = row.source_file
        """,
        rows=rows,
    ).consume()


def _upsert_passages_tx(tx: ManagedTransaction, rows: list[dict]) -> list[str]:
    result = tx.run(
        """
        UNWIND $rows AS row
        MERGE (p:SourcePassage {passage_id: row.passage_id})
        SET p.verbatim_text = row.verbatim_text,
            p.section = row.section,
            p.page_number = row.page_number,
            p.source_ref = row.source_ref,
            p.section_id = row.section_id,
            p.section_path = row.section_path,
            p.recommendation_id = row.recommendation_id,
            p.parent_passage_id = row.parent_passage_id,
            p.passage_type = row.passage_type,
            p.sentence_ids = row.sentence_ids,
            p.dependencies_json = row.dependencies_json,
            p.metadata_json = row.metadata_json
        WITH p, row
        OPTIONAL MATCH (g:Guideline {guideline_id: row.guideline_id})
        FOREACH (_ IN CASE WHEN g IS NOT NULL THEN [1] ELSE [] END |
            MERGE (g)-[:CONTAINS_PASSAGE]->(p)
        )
        WITH p, row, g
        WHERE g IS NULL
        RETURN collect(row.passage_id) AS orphans
        """,
        rows=rows,
    )
    record = result.single()
    result.consume()
    return record["orphans"] if record else []


def _link_parent_passages_tx(tx: ManagedTransaction) -> None:
    tx.run(
        """
        MATCH (child:SourcePassage)
        WHERE child.parent_passage_id <> ''
        MATCH (parent:SourcePassage {passage_id: child.parent_passage_id})
        MERGE (child)-[:CHILD_OF]->(parent)
        """
    ).consume()


def load_guidelines_and_passages(
    driver,
    batch_size: int = 200,
    replace_passages: bool = False,
) -> None:
    if not PASSAGES_PATH.exists():
        raise FileNotFoundError(f"Run pdf_loader first; missing {PASSAGES_PATH}")

    guideline_rows = [g.model_dump() for g in GUIDELINE_CATALOG]
    all_orphans: list[str] = []

    with driver.session() as session:
        if replace_passages:
            session.execute_write(
                lambda tx: tx.run("MATCH (p:SourcePassage) DETACH DELETE p").consume()
            )

        session.execute_write(_upsert_guidelines_tx, guideline_rows)
        for batch in tqdm(
            iter_validated_passage_batches(PASSAGES_PATH, batch_size=batch_size),
            desc="[neo4j] loading passages",
            unit="batch",
        ):
            orphans = session.execute_write(_upsert_passages_tx, batch)
            all_orphans.extend(orphans)

        if all_orphans:
            raise ValueError(f"Found {len(all_orphans)} orphan passages with unknown guideline_id: {all_orphans[:5]}")

        session.execute_write(_link_parent_passages_tx)

        counts = session.run(
            "MATCH (g:Guideline) WITH count(g) AS gs MATCH (p:SourcePassage) RETURN gs, count(p) AS ps"
        ).single()
        if counts:
            print(f"[neo4j] loaded {counts['gs']} Guidelines and {counts['ps']} SourcePassages (0 orphans)")


def _chunked(rows: list[dict], size: int = 500) -> Iterator[list[dict]]:
    for i in range(0, len(rows), size):
        yield rows[i : i + size]


def load_extracted_knowledge(driver, bundle: ExtractedKnowledgeBundle, replace_layer2: bool = True) -> None:
    """Persist Recommendations, Conditions, ConditionGroups, PatientFactors, Interventions, Evidence & edges."""
    with driver.session() as session:
        if replace_layer2:
            session.execute_write(
                lambda tx: tx.run(
                    "MATCH (n) WHERE n:Recommendation OR n:Condition OR n:ConditionGroup "
                    "OR n:Evidence OR n:Intervention OR n:PatientFactor DETACH DELETE n"
                ).consume()
            )
        if bundle.interventions:
            i_rows = [i.model_dump() for i in bundle.interventions]
            for batch in _chunked(i_rows, 500):
                session.execute_write(
                    lambda tx, rows=batch: tx.run(
                        """
                        UNWIND $rows AS row
                        MERGE (i:Intervention {intervention_id: row.intervention_id})
                        SET i.canonical_name = row.canonical_name,
                            i.drug_class = coalesce(row.drug_class, ''),
                            i.action_type = row.action_type
                        """,
                        rows=rows,
                    ).consume()
                )
        if bundle.patient_factors:
            f_rows = [f.model_dump() for f in bundle.patient_factors]
            for batch in _chunked(f_rows, 500):
                session.execute_write(
                    lambda tx, rows=batch: tx.run(
                        """
                        UNWIND $rows AS row
                        MERGE (f:PatientFactor {factor_id: row.factor_id})
                        SET f.canonical_name = row.canonical_name,
                            f.category = row.category,
                            f.value_type = row.value_type,
                            f.unit = coalesce(row.unit, '')
                        """,
                        rows=rows,
                    ).consume()
                )
        if bundle.condition_groups:
            cg_rows = [cg.model_dump() for cg in bundle.condition_groups]
            for batch in _chunked(cg_rows, 500):
                session.execute_write(
                    lambda tx, rows=batch: tx.run(
                        """
                        UNWIND $rows AS row
                        MERGE (cg:ConditionGroup {group_id: row.group_id})
                        SET cg.logic_op = row.logic_op,
                            cg.parent_group_id = coalesce(row.parent_group_id, ''),
                            cg.description = row.description
                        """,
                        rows=rows,
                    ).consume()
                )
        if bundle.recommendations:
            r_rows = [r.model_dump() for r in bundle.recommendations]
            for batch in _chunked(r_rows, 500):
                session.execute_write(
                    lambda tx, rows=batch: tx.run(
                        """
                        UNWIND $rows AS row
                        MERGE (r:Recommendation {rec_id: row.rec_id})
                        SET r.guideline_id = row.guideline_id,
                            r.action = row.action,
                            r.action_type = row.action_type,
                            r.direction = row.direction,
                            r.strength = row.strength,
                            r.strength_level = row.strength_level,
                            r.target_population = row.target_population,
                            r.page_number = row.page_number,
                            r.source_ref = row.source_ref,
                            r.sentence_ids = row.sentence_ids,
                            r.confidence = row.confidence,
                            r.uncertain = row.uncertain
                        WITH r, row
                        OPTIONAL MATCH (p:SourcePassage {passage_id: row.passage_id})
                        FOREACH (_ IN CASE WHEN p IS NOT NULL THEN [1] ELSE [] END |
                            MERGE (r)-[:SUPPORTED_BY]->(p)
                        )
                        WITH r, row
                        OPTIONAL MATCH (i:Intervention {intervention_id: row.intervention_id})
                        FOREACH (_ IN CASE WHEN i IS NOT NULL THEN [1] ELSE [] END |
                            MERGE (r)-[:RECOMMENDS]->(i)
                        )
                        """,
                        rows=rows,
                    ).consume()
                )
        if bundle.conditions:
            c_rows = [c.model_dump() for c in bundle.conditions]
            for batch in _chunked(c_rows, 500):
                session.execute_write(
                    lambda tx, rows=batch: tx.run(
                        """
                        UNWIND $rows AS row
                        MERGE (c:Condition {cond_id: row.cond_id})
                        SET c.role = row.role,
                            c.attribute = row.attribute,
                            c.operator = row.operator,
                            c.value = row.value,
                            c.unit = coalesce(row.unit, ''),
                            c.normalized_value = coalesce(row.normalized_value, row.value),
                            c.normalized_unit = coalesce(row.normalized_unit, ''),
                            c.logic_group = row.logic_group,
                            c.group_id = coalesce(row.group_id, ''),
                            c.parent_group_id = coalesce(row.parent_group_id, ''),
                            c.page_number = row.page_number,
                            c.source_ref = row.source_ref,
                            c.passage_id = row.passage_id,
                            c.factor_id = coalesce(row.factor_id, ''),
                            c.confidence = row.confidence,
                            c.uncertain = row.uncertain,
                            c.is_definitive = row.is_definitive
                        WITH c, row
                        OPTIONAL MATCH (r:Recommendation {rec_id: row.rec_id})
                        FOREACH (_ IN CASE WHEN r IS NOT NULL AND row.role = 'exclusion' THEN [1] ELSE [] END |
                            MERGE (r)-[:EXCLUDES]->(c)
                        )
                        FOREACH (_ IN CASE WHEN r IS NOT NULL AND row.role <> 'exclusion' THEN [1] ELSE [] END |
                            MERGE (r)-[:CONDITIONAL_ON]->(c)
                        )
                        WITH c, row
                        OPTIONAL MATCH (f:PatientFactor {factor_id: row.factor_id})
                        FOREACH (_ IN CASE WHEN f IS NOT NULL THEN [1] ELSE [] END |
                            MERGE (c)-[:REFERENCES]->(f)
                        )
                        WITH c, row
                        OPTIONAL MATCH (cg:ConditionGroup {group_id: row.group_id})
                        FOREACH (_ IN CASE WHEN cg IS NOT NULL AND coalesce(row.group_id, '') <> '' THEN [1] ELSE [] END |
                            MERGE (c)-[:IN_GROUP]->(cg)
                        )
                        WITH c, row
                        OPTIONAL MATCH (p:SourcePassage {passage_id: row.passage_id})
                        FOREACH (_ IN CASE WHEN p IS NOT NULL THEN [1] ELSE [] END |
                            MERGE (c)-[:SUPPORTED_BY]->(p)
                        )
                        """,
                        rows=rows,
                    ).consume()
                )
        if bundle.evidences:
            e_rows = [e.model_dump() for e in bundle.evidences]
            for batch in _chunked(e_rows, 500):
                session.execute_write(
                    lambda tx, rows=batch: tx.run(
                        """
                        UNWIND $rows AS row
                        MERGE (e:Evidence {evidence_id: row.evidence_id})
                        SET e.certainty = row.certainty,
                            e.outcomes = row.outcomes,
                            e.benefit_risk_summary = row.benefit_risk_summary,
                            e.confidence = row.confidence,
                            e.uncertain = row.uncertain
                        WITH e, row
                        OPTIONAL MATCH (p:SourcePassage {passage_id: row.passage_id})
                        FOREACH (_ IN CASE WHEN p IS NOT NULL THEN [1] ELSE [] END |
                            MERGE (e)-[:SUPPORTED_BY]->(p)
                        )
                        WITH e, row
                        OPTIONAL MATCH (r:Recommendation)-[:SUPPORTED_BY]->(rp:SourcePassage {passage_id: row.passage_id})
                        FOREACH (_ IN CASE WHEN r IS NOT NULL THEN [1] ELSE [] END |
                            MERGE (r)-[:SUPPORTED_BY]->(e)
                        )
                        """,
                        rows=rows,
                    ).consume()
                )
        if bundle.semantic_edges:
            edges_by_type: dict[str, list[dict]] = {}
            for edge in bundle.semantic_edges:
                edges_by_type.setdefault(edge.edge_type.value, []).append(
                    {
                        "src_id": edge.source_id,
                        "src_label": edge.source_label.value if hasattr(edge.source_label, "value") else str(edge.source_label),
                        "tgt_id": edge.target_id,
                        "tgt_label": edge.target_label.value if hasattr(edge.target_label, "value") else str(edge.target_label),
                        "props_json": json.dumps(edge.properties, ensure_ascii=False),
                    }
                )
            id_prop_map = {
                "Recommendation": "rec_id",
                "Condition": "cond_id",
                "ConditionGroup": "group_id",
                "PatientFactor": "factor_id",
                "Evidence": "evidence_id",
                "Intervention": "intervention_id",
                "SourcePassage": "passage_id",
                "Guideline": "guideline_id",
            }
            for etype, erows in tqdm(edges_by_type.items(), desc="[neo4j] semantic edges", unit="type"):
                sub: dict[tuple[str, str], list[dict]] = {}
                for er in erows:
                    sub.setdefault((er["src_label"], er["tgt_label"]), []).append(er)
                for (sl, tl), srows in sub.items():
                    sp = id_prop_map[sl]
                    tp = id_prop_map[tl]
                    cypher = (
                        f"UNWIND $rows AS row "
                        f"MATCH (a:{sl} {{{sp}: row.src_id}}), (b:{tl} {{{tp}: row.tgt_id}}) "
                        f"MERGE (a)-[rel:{etype}]->(b) "
                        f"SET rel.props_json = row.props_json"
                    )
                    for batch in _chunked(srows, 500):
                        session.execute_write(lambda tx, q=cypher, r=batch: tx.run(q, rows=r).consume())
    print(
        f"[neo4j] loaded Layer 2: {len(bundle.recommendations)} Recs, "
        f"{len(bundle.conditions)} Conditions, {len(bundle.patient_factors)} Factors, "
        f"{len(bundle.interventions)} Interventions, {len(bundle.semantic_edges)} SemanticEdges"
    )


if __name__ == "__main__":
    drv = get_driver()
    try:
        drv.verify_connectivity()
        init_constraints(drv)
        load_guidelines_and_passages(drv, replace_passages=True)
        bundle_path = ROOT / "data" / "processed" / "knowledge_bundle.json"
        if bundle_path.exists():
            bundle = ExtractedKnowledgeBundle(**json.loads(bundle_path.read_text(encoding="utf-8")))
            load_extracted_knowledge(drv, bundle)
    finally:
        drv.close()
