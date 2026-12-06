from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Optional

import chromadb
from sentence_transformers import SentenceTransformer

from src.ingest.vector_store import CHROMA_DIR, COLLECTION_NAME, EMBED_MODEL_NAME, get_compute_device
from src.kg.neo4j_client import get_driver

ROOT = Path(__file__).resolve().parents[2]
QUERY_CACHE_PATH = ROOT / "data" / "cache" / "query_hits.json"

_EMBED_MODEL: Optional[SentenceTransformer] = None
_CHROMA_COLLECTION = None

GUIDELINE_MENTION_PATTERNS: list[tuple[re.Pattern[str], list[str]]] = [
    (re.compile(r"\bADA\s*2025\b", re.I), ["ADA_2025"]),
    (re.compile(r"\bADA\s*2024\b", re.I), ["ADA_2024"]),
    (re.compile(r"\bADA\s+Standards\b", re.I), ["ADA_2024", "ADA_2025"]),
    (re.compile(r"\bKDIGO\b", re.I), ["KDIGO_2024"]),
    (re.compile(r"\bNICE\b|\bNG203\b", re.I), ["NICE_NG203"]),
    (re.compile(r"\bUKKA\b", re.I), ["UKKA_2023"]),
]

OUT_OF_SCOPE_CUES = re.compile(
    r"\b(herbal|supplement|homeopath|ayurved|acupuncture|reverse\s+.*fibrosis)\b",
    re.I,
)


def detect_target_guidelines(query: str) -> list[str]:
    targets: list[str] = []
    for pat, gids in GUIDELINE_MENTION_PATTERNS:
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


def _load_query_cache() -> dict[str, list[dict[str, Any]]]:
    if not QUERY_CACHE_PATH.exists():
        return {}
    try:
        return json.loads(QUERY_CACHE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_query_cache(cache: dict[str, list[dict[str, Any]]]) -> None:
    QUERY_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    QUERY_CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")


def retrieve_chroma_hits(
    query: str,
    top_k: int = 8,
    guideline_filter: Optional[list[str]] = None,
    use_cache: bool = True,
) -> list[dict[str, Any]]:
    """Retrieve top-k passages from ChromaDB (PubMedBERT on GPU), with optional guideline filter."""
    gkey = ",".join(sorted(guideline_filter)) if guideline_filter else "ALL"
    cache_key = hashlib.sha256(f"{EMBED_MODEL_NAME}::k={top_k}::g={gkey}::{query}".encode("utf-8")).hexdigest()
    cache = _load_query_cache() if use_cache else {}
    if use_cache and cache_key in cache:
        return cache[cache_key]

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
        cache[cache_key] = hits
        _save_query_cache(cache)
    return hits


def fetch_neo4j_subgraph(passage_ids: list[str]) -> dict[str, Any]:
    """Jump from ChromaDB passage_ids into Neo4j to pull Recommendations, Conditions, Factors & Conflicts."""
    if not passage_ids:
        return {"recommendations": [], "conflicts": []}

    drv = get_driver()
    try:
        with drv.session() as session:
            rec_rows = session.run(
                """
                MATCH (p:SourcePassage)
                WHERE p.passage_id IN $pids
                OPTIONAL MATCH (r:Recommendation)-[:SUPPORTED_BY]->(p)
                WITH r, p WHERE r IS NOT NULL
                MATCH (g:Guideline {guideline_id: r.guideline_id})
                OPTIONAL MATCH (r)-[:RECOMMENDS]->(i:Intervention)
                OPTIONAL MATCH (r)-[:SUPPORTED_BY]->(e:Evidence)
                OPTIONAL MATCH (r)-[ce:CONDITIONAL_ON|EXCLUDES]->(c:Condition)
                OPTIONAL MATCH (c)-[:REFERENCES]->(f:PatientFactor)
                RETURN r, g, i, e, p,
                       collect(DISTINCT c {.*, factor_id: f.factor_id}) AS conditions
                """,
                pids=passage_ids,
            ).data()

            rec_ids = [row["r"]["rec_id"] for row in rec_rows if row.get("r")]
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
                    OPTIONAL MATCH (c2)-[:REFERENCES]->(f2:PatientFactor)
                    RETURN r1.rec_id AS source_rec_id,
                           type(rel) AS rel_type,
                           r2, g2, i2, e2, p2,
                           collect(DISTINCT c2 {.*, factor_id: f2.factor_id}) AS conditions
                    """,
                    rids=rec_ids,
                ).data()

        return {"recommendations": rec_rows, "conflicts": conflict_rows}
    finally:
        drv.close()


def _is_topic_ungrounded(query: str, hits: list[dict[str, Any]]) -> bool:
    """Detect out-of-scope interventions/topics not present in any retrieved passage."""
    m = OUT_OF_SCOPE_CUES.search(query)
    if m:
        term = m.group(1).lower()
        combined = " ".join(h["text"].lower() for h in hits)
        if term not in combined:
            return True
    return False


def retrieve_hybrid_context(query: str, top_k: int = 8, min_similarity: float = 0.42) -> dict[str, Any]:
    """Full ChromaDB -> Neo4j hybrid retrieval with guideline targeting & out-of-scope abstain guard."""
    target_guidelines = detect_target_guidelines(query)
    hits = retrieve_chroma_hits(
        query,
        top_k=top_k,
        guideline_filter=target_guidelines if target_guidelines else None,
    )
    best_sim = max((h["similarity"] for h in hits), default=0.0)
    if not hits or best_sim < min_similarity or _is_topic_ungrounded(query, hits):
        return {
            "abstain": True,
            "best_similarity": best_sim,
            "target_guidelines": target_guidelines,
            "hits": hits,
            "subgraph": {"recommendations": [], "conflicts": []},
        }

    lookup_ids: list[str] = []
    for h in hits:
        lookup_ids.append(h["passage_id"])
        if h["parent_passage_id"]:
            lookup_ids.append(h["parent_passage_id"])
    lookup_ids = list(dict.fromkeys(lookup_ids))

    subgraph = fetch_neo4j_subgraph(lookup_ids)
    return {
        "abstain": False,
        "best_similarity": best_sim,
        "target_guidelines": target_guidelines,
        "hits": hits,
        "subgraph": subgraph,
    }
