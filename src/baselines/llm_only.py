"""
llm_only.py — Baseline B1: the LLM alone, no retrieval, no graph, no clarifying questions.

The model answers from what it learnt in training. It is told which guidelines the
question is about so its answer can be compared with the others on the same footing.

    python src/baselines/llm_only.py --query "Should an SGLT2 inhibitor be started at eGFR 18?"

Location: <project>/src/baselines/llm_only.py
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
from llm import LLMError, Ollama  # type:ignore

SYSTEM = """You are a clinical assistant answering questions about chronic kidney disease (CKD) using these guidelines:
KDIGO 2024, NICE NG203, ADA Standards of Care 2024 and 2025 (Section 11), and the UK Kidney Association 2023 SGLT2
inhibitor guideline.
Answer in 3-8 sentences. Name the guideline (and recommendation number, if you know it) for each statement.
If guidelines disagree, say so. If the question cannot be answered from these guidelines, set
"insufficient_evidence" to true and say so.
Return JSON {"insufficient_evidence": true|false, "answer": "..."}."""

SCHEMA = {"type": "object", "properties": {"insufficient_evidence": {"type": "boolean"}, "answer": {"type": "string"}},
          "required": ["insufficient_evidence", "answer"]}


def answer(llm, query: str) -> dict:
    try:
        data = llm.chat_json([{"role": "system", "content": SYSTEM}, {"role": "user", "content": query}],
                             SCHEMA, num_predict=700)
    except LLMError as e:
        data = {"insufficient_evidence": False, "answer": f"(answer generation failed: {e})"}
    return {"type": "answer", "answer": data.get("answer", "").strip(),
            "insufficient_evidence": bool(data.get("insufficient_evidence")), "sources": [], "trace": ""}


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", required=True)
    ap.add_argument("--model")
    a = ap.parse_args()
    print(answer(Ollama(a.model), a.query)["answer"])