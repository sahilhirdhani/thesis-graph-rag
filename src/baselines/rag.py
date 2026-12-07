"""
rag.py — Baseline B2: standard RAG. Retrieve the top-k passages (recommendations and
rationale text) with the same embedding index the full system uses, give them to the
LLM, answer. No graph, no conditions, no clarifying questions.

    python src/baselines/rag.py --query "Should an SGLT2 inhibitor be started at eGFR 18?"

Location: <project>/src/baselines/rag.py
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ingest"))
from llm import LLMError, Ollama  # type:ignore

K = 6
LABEL = {"kdigo_2024": "KDIGO 2024", "ada_2024": "ADA 2024", "ada_2025": "ADA 2025",
         "nice_ng203": "NICE NG203", "ukka_2023": "UKKA 2023"}

SYSTEM = """You answer a clinician's question about chronic kidney disease using ONLY the guideline passages provided.
Cite each statement with the passage label in square brackets, e.g. [NICE NG203 1.6.4].
If the passages disagree, say so and give each guideline's position.
If the passages do not answer the question, set "insufficient_evidence" to true and say what is missing.
Write 3-8 sentences. Return JSON {"insufficient_evidence": true|false, "answer": "..."}."""

SCHEMA = {"type": "object", "properties": {"insufficient_evidence": {"type": "boolean"}, "answer": {"type": "string"}},
          "required": ["insufficient_evidence", "answer"]}


def label(hit: dict) -> str:
    loc = hit["id"].split(":", 1)[1] if hit["kind"] == "rec" else "rationale"
    return f"{LABEL[hit['source']]} {loc}"


def answer(llm, retriever, query: str, k: int = K) -> dict:
    hits = retriever.search(query, k)
    passages = "\n\n".join(f"[{label(h)}, p.{h['page']}] {h['text'][:900]}" for h in hits)
    msgs = [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"Question: {query}\n\nPASSAGES\n{passages}"}]
    try:
        data = llm.chat_json(msgs, SCHEMA, num_predict=700)
    except LLMError as e:
        data = {"insufficient_evidence": False, "answer": f"(answer generation failed: {e})"}
    return {"type": "answer", "answer": data.get("answer", "").strip(),
            "insufficient_evidence": bool(data.get("insufficient_evidence")),
            "sources": [f"{label(h)}, p.{h['page']}" for h in hits], "trace": "",
            "retrieved": [h["id"] for h in hits]}


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    from build_index import Retriever # type:ignore
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", required=True)
    ap.add_argument("--model")
    ap.add_argument("-k", type=int, default=K)
    a = ap.parse_args()
    res = answer(Ollama(a.model), Retriever(), a.query, a.k)
    print(res["answer"] + "\n\nSources:\n" + "\n".join("- " + s for s in res["sources"]))