from __future__ import annotations

import json
from pathlib import Path
import chromadb
import torch
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[2]
PASSAGES_PATH = ROOT / "data" / "processed" / "passages.jsonl"
CHROMA_DIR = ROOT / "data" / "chroma_db"
COLLECTION_NAME = "ckd_guidelines"
EMBED_MODEL_NAME = "NeuML/pubmedbert-base-embeddings"


def get_compute_device() -> str:
    return "cuda" if torch.cuda.is_available() else "cpu"


def build_vector_store(batch_size: int = 16, index_parents: bool = False) -> chromadb.Collection:
    if not PASSAGES_PATH.exists():
        raise FileNotFoundError(f"Run pdf_loader first; missing {PASSAGES_PATH}")

    all_records = [json.loads(line) for line in PASSAGES_PATH.open("r", encoding="utf-8")]
    if index_parents:
        records = all_records
    else:
        records = [r for r in all_records if not r.get("metadata", {}).get("is_parent", False)]

    device = get_compute_device()
    print(f"[chroma] loading {EMBED_MODEL_NAME} on device={device}", flush=True)
    model = SentenceTransformer(EMBED_MODEL_NAME, device=device)
    print(f"[chroma] model loaded, opening {CHROMA_DIR}", flush=True)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine", "embed_model": EMBED_MODEL_NAME},
    )

    print(f"[chroma] encoding {len(records)} passages (batch_size={batch_size})...", flush=True)
    for i in tqdm(range(0, len(records), batch_size), desc="[chroma] embedding", unit="batch"):
        batch = records[i : i + batch_size]
        texts = [r["verbatim_text"] for r in batch]
        ids = [r["passage_id"] for r in batch]
        metadatas = [
            {
                "guideline_id": r["guideline_id"],
                "page_number": int(r["page_number"]),
                "section": r.get("section") or "",
                "section_path": " > ".join(r.get("section_path") or []),
                "recommendation_id": r.get("recommendation_id") or "",
                "parent_passage_id": r.get("parent_passage_id") or "",
                "passage_type": r.get("passage_type") or "GENERAL",
                "source_ref": r["source_ref"],
            }
            for r in batch
        ]
        embeddings = model.encode(texts, batch_size=batch_size, show_progress_bar=False).tolist()
        collection.add(ids=ids, documents=texts, metadatas=metadatas, embeddings=embeddings)

    print(f"[chroma] indexed {collection.count()} passages into {CHROMA_DIR} ({EMBED_MODEL_NAME} on {device})", flush=True)
    return collection


def query_passages(query: str, top_k: int = 5) -> dict:
    device = get_compute_device()
    model = SentenceTransformer(EMBED_MODEL_NAME, device=device)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_collection(COLLECTION_NAME)
    q_emb = model.encode([query], show_progress_bar=False).tolist()
    return collection.query(query_embeddings=q_emb, n_results=top_k)


if __name__ == "__main__":
    build_vector_store()
    res = query_passages("SGLT2 inhibitor eGFR threshold in CKD", top_k=3)
    for pid, meta in zip(res["ids"][0], res["metadatas"][0]):
        print(f"  hit: {pid} | {meta['passage_type']} | {meta['source_ref']}")
