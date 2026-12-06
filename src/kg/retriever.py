from __future__ import annotations

import hashlib
import re
from typing import Any, Optional

import chromadb
from sentence_transformers import SentenceTransformer

from src.engine.llm_router import cache_get, cache_set
from src.ingest.vector_store import CHROMA_DIR, COLLECTION_NAME, EMBED_MODEL_NAME, get_compute_device
from src.kg.neo4j_client import get_driver

_EMBED_MODEL: Optional[SentenceTransformer] = None
_CHROMA_COLLECTION = None
_NEO4J_DRIVER = None

GUIDELINE_MENTION_PATTERNS: list[tuple[re.Pattern[str], list[str]]] = [
    (re.compile(r"\bADA\s*2025\b", re.I), ["ADA_2025"]),
    (re.compile(r"\bADA\s*2024\b", re.I), ["ADA_2024"]),
    (re.compile(r"\bADA\s+Standards\b", re.I), ["ADA_2024", "ADA_2025"]),
    (re.compile(r"\bADA\b", re.I), ["ADA_2025", "ADA_2024"]),
    (re.compile(r"\bKDIGO\b", re.I), ["KDIGO_2024"]),
    (re.compile(r"\bNICE\b|\bNG203\b", re.I), ["NICE_NG203"]),
    (re.compile(r"\b(?:UKKA|UK\s+Kidney\s+Association)\b", re.I), ["UKKA_2023"]),
]

OUT_OF_SCOPE_CUES = re.compile(
    r"\b(herbal|supplement|homeopath|ayurved|acupuncture|reverse\s+.*fibrosis)\b",
    re.I,
)


def detect_target_guidelines(query: str) -> list[str]:
    targets: list[str] = []
    for pat, gids in GUIDELINE_MENTION_PATTERNS:
        if pat.pattern == r"\bADA\b" and any(t.startswith("ADA_") for t in targets):
            continue
        if pat.search(query):
            for g in gids:
                if g not in targets:
                    targets.append(g)
    return targets


def _get_embed_model() -> SentenceTransformer:
    global _EMBED_MODEL
    if _EMBED_MODEL is None:
        _EMBED_MODEL = SentenceTransformer(EMBED_MODEL_NAME, device=get_compute_device())
    return _EMBED_MODEL


def _get_chroma_collection():
    global _CHROMA_COLLECTION
    if _CHROMA_COLLECTION is None:
        client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        _CHROMA_COLLECTION = client.get_collection(COLLECTION_NAME)
    return _CHROMA_COLLECTION


def _get_neo4j_driver():
    global _NEO4J_DRIVER
    if _NEO4J_DRIVER is None:
        _NEO4J_DRIVER = get_driver()
    return _NEO4J_DRIVER


def close_driver() -> None:
    global _NEO4J_DRIVER
    if _NEO4J_DRIVER is not None:
        _NEO4J_DRIVER.close()
        _NEO4J_DRIVER = None


def retrieve_chroma_hits(
    query: str,
    top_k: int = 8,
    guideline_filter: Optional[list[str]] = None,
    use_cache: bool = True,
) -> list[dict[str, Any]]:
    """Retrieve top-k passages from ChromaDB (PubMedBERT on GPU), with optional guideline filter."""
    gkey = ",".join(sorted(guideline_filter)) if guideline_filter else "ALL"
    cache_key = hashlib.sha256(f"{EMBED_MODEL_NAME}::k={top_k}::g={gkey}::{query}".encode("utf-8")).hexdigest()
    if use_cache:
        cached_hits = cache_get("chroma_hits", cache_key)
        if isinstance(cached_hits, list):
            return cached_hits

    model = _get_embed_model()
    collection = _get_chroma_collection()
    q_emb = model.encode([query], show_progress_bar=False).tolist()

    where_clause = None
    if guideline_filter and len(guideline_filter) == 1:
        where_clause = {"guideline_id": guideline_filter[0]}
    elif guideline_filter and len(guideline_filter) > 1:
        where_clause = {"guideline_id": {"$in": guideline_filter}}

    res = collection.query(query_embeddings=q_emb, n_results=top_k, where=where_clause)

    hits: list[dict[str, Any]] = []
    ids = res.get("ids", [[]])[0]
    docs = res.get("documents", [[]])[0]
    metas = res.get("metadatas", [[]])[0]
    dists = res.get("distances", [[]])[0]

    for pid, doc, meta, dist in zip(ids, docs, metas, dists):
        sim = round(1.0 - float(dist), 4)
        hits.append(
            {
                "passage_id": pid,
                "parent_passage_id": meta.get("parent_passage_id") or "",
                "guideline_id": meta.get("guideline_id", ""),
                "page_number": int(meta.get("page_number", 0)),
                "section": meta.get("section", ""),
                "source_ref": meta.get("source_ref", ""),
                "passage_type": meta.get("passage_type", "GENERAL"),
                "similarity": sim,
                "text": doc,
            }
        )

    if use_cache:
        cache_set("chroma_hits", cache_key, hits, model=EMBED_MODEL_NAME)
    return hits


def fetch_neo4j_subgraph(passage_ids: list[str]) -> dict[str, Any]:
    """Jump from ChromaDB passage_ids into Neo4j to pull Recommendations, Conditions, Factors & Conflicts."""
    if not passage_ids:
        return {"recommendations": [], "conflicts": []}

    drv = _get_neo4j_driver()
    with drv.session() as session:
        raw_rec_rows = session.run(
            """
            MATCH (p:SourcePassage)
            WHERE p.passage_id IN $pids
            OPTIONAL MATCH (r:Recommendation)-[:SUPPORTED_BY]->(p)
            WITH r, p WHERE r IS NOT NULL
            MATCH (g:Guideline {guideline_id: r.guideline_id})
            OPTIONAL MATCH (r)-[:RECOMMENDS]->(i:Intervention)
            OPTIONAL MATCH (r)-[:SUPPORTED_BY]->(e:Evidence)
            OPTIONAL MATCH (r)-[ce:CONDITIONAL_ON|EXCLUDES]->(c:Condition)
            OPTIONAL MATCH (c)-[:SUPPORTED_BY]->(cp:SourcePassage)
            OPTIONAL MATCH (c)-[:REFERENCES]->(f:PatientFactor)
            RETURN r, g, i, e, p,
                   collect(DISTINCT c {
                       .*,
                       factor_id: coalesce(f.factor_id, c.factor_id),
                       factor_name: f.canonical_name,
                       passage_id: coalesce(cp.passage_id, c.passage_id),
                       condition_source_text: cp.verbatim_text,
                       source_ref: coalesce(cp.source_ref, c.source_ref)
                   }) AS conditions
            """,
            pids=passage_ids,
        ).data()

        dedup_recs: dict[str, dict[str, Any]] = {}
        for row in raw_rec_rows:
            r_obj = row.get("r")
            if not r_obj or "rec_id" not in r_obj:
                continue
            rid = r_obj["rec_id"]
            if rid not in dedup_recs:
                dedup_recs[rid] = row
            else:
                existing = dedup_recs[rid]
                if len(row.get("conditions", [])) > len(existing.get("conditions", [])):
                    dedup_recs[rid] = row
                elif existing.get("e") is None and row.get("e") is not None:
                    dedup_recs[rid] = row
        rec_rows = list(dedup_recs.values())

        rec_ids = list(dedup_recs.keys())
        conflict_rows = []
        if rec_ids:
            conflict_rows = session.run(
                """
                MATCH (r1:Recommendation)-[rel:CONTRADICTS|SUPERSEDES]-(r2:Recommendation)
                WHERE r1.rec_id IN $rids
                MATCH (g2:Guideline {guideline_id: r2.guideline_id})
                OPTIONAL MATCH (r2)-[:SUPPORTED_BY]->(p2:SourcePassage)
                OPTIONAL MATCH (r2)-[:SUPPORTED_BY]->(e2:Evidence)
                OPTIONAL MATCH (r2)-[:RECOMMENDS]->(i2:Intervention)
                OPTIONAL MATCH (r2)-[:CONDITIONAL_ON|EXCLUDES]->(c2:Condition)
                OPTIONAL MATCH (c2)-[:SUPPORTED_BY]->(cp2:SourcePassage)
                OPTIONAL MATCH (c2)-[:REFERENCES]->(f2:PatientFactor)
                WITH r1, rel, r2, g2, i2, e2, p2, c2, cp2, f2
                RETURN r1.rec_id AS source_rec_id,
                       type(rel) AS rel_type,
                       CASE WHEN type(rel) = 'SUPERSEDES' THEN startNode(rel).rec_id ELSE null END
                           AS supersedes_newer_rec_id,
                       r2, g2, i2, e2, p2,
                       collect(DISTINCT c2 {
                           .*,
                           factor_id: coalesce(f2.factor_id, c2.factor_id),
                           factor_name: f2.canonical_name,
                           passage_id: coalesce(cp2.passage_id, c2.passage_id),
                           condition_source_text: cp2.verbatim_text,
                           source_ref: coalesce(cp2.source_ref, c2.source_ref)
                       }) AS conditions
                """,
                rids=rec_ids,
            ).data()

    return {"recommendations": rec_rows, "conflicts": conflict_rows}


def _is_topic_ungrounded(query: str, hits: list[dict[str, Any]]) -> bool:
    """Detect out-of-scope interventions/topics not present in any retrieved passage."""
    m = OUT_OF_SCOPE_CUES.search(query)
    if m:
        term = m.group(1).lower()
        combined = " ".join(h["text"].lower() for h in hits)
        if term not in combined:
            return True
    return False


def retrieve_hybrid_context(
    query: str,
    top_k: int = 8,
    min_similarity: float = 0.42,
    use_cache: bool = True,
) -> dict[str, Any]:
    """Full ChromaDB -> Neo4j hybrid retrieval with guideline targeting & out-of-scope abstain guard."""
    target_guidelines = detect_target_guidelines(query)
    hits = retrieve_chroma_hits(
        query,
        top_k=top_k,
        guideline_filter=target_guidelines if target_guidelines else None,
        use_cache=use_cache,
    )
    best_sim = max((h["similarity"] for h in hits), default=0.0)
    retrieval_diagnostics = {
        "target_guidelines": target_guidelines,
        "hit_count": len(hits),
        "best_similarity": best_sim,
        "min_similarity": min_similarity,
        "abstain_reasons": [],
    }
    if not hits:
        retrieval_diagnostics["abstain_reasons"].append("no_passage_hits")
    if hits and best_sim < min_similarity:
        retrieval_diagnostics["abstain_reasons"].append("below_similarity_threshold")
    if _is_topic_ungrounded(query, hits):
        retrieval_diagnostics["abstain_reasons"].append("topic_not_grounded_in_hits")

    if retrieval_diagnostics["abstain_reasons"]:
        return {
            "abstain": True,
            "best_similarity": best_sim,
            "target_guidelines": target_guidelines,
            "hits": hits,
            "subgraph": {"recommendations": [], "conflicts": []},
            "diagnostics": {
                "retrieval": retrieval_diagnostics,
                "graph": {"recommendation_rows": 0, "conflict_rows": 0},
            },
        }

    lookup_ids: list[str] = []
    for h in hits:
        lookup_ids.append(h["passage_id"])
        if h["parent_passage_id"]:
            lookup_ids.append(h["parent_passage_id"])
    lookup_ids = list(dict.fromkeys(lookup_ids))

    subgraph = fetch_neo4j_subgraph(lookup_ids)
    graph_diagnostics = {
        "lookup_passage_count": len(lookup_ids),
        "recommendation_rows": len(subgraph.get("recommendations", [])),
        "conflict_rows": len(subgraph.get("conflicts", [])),
    }
    return {
        "abstain": False,
        "best_similarity": best_sim,
        "target_guidelines": target_guidelines,
        "hits": hits,
        "subgraph": subgraph,
        "diagnostics": {
            "retrieval": retrieval_diagnostics,
            "graph": graph_diagnostics,
        },
    }
