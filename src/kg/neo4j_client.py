from __future__ import annotations

import json
import os
from pathlib import Path
from dotenv import load_dotenv
from neo4j import GraphDatabase

from src.kg.schema import GUIDELINE_CATALOG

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
        "CREATE CONSTRAINT factor_id IF NOT EXISTS FOR (f:PatientFactor) REQUIRE f.factor_id IS UNIQUE",
        "CREATE CONSTRAINT evidence_id IF NOT EXISTS FOR (e:Evidence) REQUIRE e.evidence_id IS UNIQUE",
        "CREATE CONSTRAINT intervention_id IF NOT EXISTS FOR (i:Intervention) REQUIRE i.intervention_id IS UNIQUE",
    ]
    with driver.session() as session:
        for cypher in constraints:
            session.run(cypher)
    print("[neo4j] schema constraints ready")


def load_guidelines_and_passages(driver, batch_size: int = 200) -> None:
    if not PASSAGES_PATH.exists():
        raise FileNotFoundError(f"Run pdf_loader first; missing {PASSAGES_PATH}")

    with driver.session() as session:
        for g in GUIDELINE_CATALOG:
            session.run(
                """
                MERGE (g:Guideline {guideline_id: $guideline_id})
                SET g.organization = $organization,
                    g.title = $title,
                    g.version = $version,
                    g.effective_date = $effective_date,
                    g.jurisdiction = $jurisdiction,
                    g.care_setting = $care_setting,
                    g.source_file = $source_file
                """,
                **g.model_dump(),
            )

        records = [json.loads(line) for line in PASSAGES_PATH.open("r", encoding="utf-8")]
        for i in range(0, len(records), batch_size):
            batch = records[i : i + batch_size]
            session.run(
                """
                UNWIND $rows AS row
                MERGE (p:SourcePassage {passage_id: row.passage_id})
                SET p.verbatim_text = row.verbatim_text,
                    p.section = row.section,
                    p.page_number = row.page_number,
                    p.source_ref = row.source_ref
                WITH p, row
                MATCH (g:Guideline {guideline_id: row.guideline_id})
                MERGE (g)-[:CONTAINS_PASSAGE]->(p)
                """,
                rows=batch,
            )

        counts = session.run(
            "MATCH (g:Guideline) WITH count(g) AS gs MATCH (p:SourcePassage) RETURN gs, count(p) AS ps"
        ).single()
        print(f"[neo4j] loaded {counts['gs']} Guidelines and {counts['ps']} SourcePassages")


if __name__ == "__main__":
    drv = get_driver()
    try:
        drv.verify_connectivity()
        init_constraints(drv)
        load_guidelines_and_passages(drv)
    finally:
        drv.close()
