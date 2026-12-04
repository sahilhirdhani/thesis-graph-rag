from __future__ import annotations

import json
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parents[2]
PASSAGES_PATH = ROOT / "data" / "processed" / "passages.jsonl"
CHROMA_DIR = ROOT / "data" / "chroma_db"
COLLECTION_NAME = "ckd_guidelines"
EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def build_vector_store(batch_size: int = 64) -> chromadb.Collection:
    if not PASSAGES_PATH.exists():
        raise FileNotFoundError(f"Run pdf_loader first; missing {PASSAGES_PATH}")

    records = [json.loads(line) for line in PASSAGES_PATH.open("r", encoding="utf-8")]
    model = SentenceTransformer(EMBED_MODEL_NAME)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    # Recreate cleanly so re-runs stay idempotent
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    for i in range(0, len(records), batch_size):
        batch = records[i : i + batch_size]
        texts = [r["verbatim_text"] for r in batch]
        ids = [r["passage_id"] for r in batch]
        metadatas = [
            {
                "guideline_id": r["guideline_id"],
                "page_number": int(r["page_number"]),
                "section": r["section"],
                "source_ref": r["source_ref"],
            }
            for r in batch
        ]
        embeddings = model.encode(texts, show_progress_bar=False).tolist()
        collection.add(ids=ids, documents=texts, metadatas=metadatas, embeddings=embeddings)

    print(f"[chroma] indexed {collection.count()} passages into {CHROMA_DIR}")
    return collection


def query_passages(query: str, top_k: int = 5) -> dict:
    model = SentenceTransformer(EMBED_MODEL_NAME)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_collection(COLLECTION_NAME)
    q_emb = model.encode([query], show_progress_bar=False).tolist()
    return collection.query(query_embeddings=q_emb, n_results=top_k)


if __name__ == "__main__":
    build_vector_store()
    res = query_passages("SGLT2 inhibitor eGFR threshold in CKD", top_k=3)
    for pid, meta in zip(res["ids"][0], res["metadatas"][0]):
        print(f"  hit: {pid} | {meta['source_ref']}")
