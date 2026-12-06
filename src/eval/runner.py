from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Callable
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.eval.metrics import SystemPrediction, evaluate_predictions

BENCHMARK_PATH = ROOT / "data" / "benchmark_48.json"
EVAL_OUT_DIR = ROOT / "data" / "eval_results"


def load_benchmark(path: Path = BENCHMARK_PATH) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["cases"]


def run_evaluation(
    system_name: str,
    system_fn: Callable[[str], SystemPrediction],
    cases: list[dict] | None = None,
    out_dir: Path = EVAL_OUT_DIR,
) -> dict:
    if cases is None:
        cases = load_benchmark()

    out_dir.mkdir(parents=True, exist_ok=True)
    predictions: list[SystemPrediction] = []

    for case in tqdm(cases, desc=f"[eval] {system_name}", unit="case"):
        pred = system_fn(case["query"])
        pred = pred.model_copy(update={"case_id": case["case_id"]})
        predictions.append(pred)

    summary = evaluate_predictions(predictions, cases)

    preds_path = out_dir / f"{system_name}_predictions.jsonl"
    with preds_path.open("w", encoding="utf-8") as f:
        for p in predictions:
            f.write(p.model_dump_json() + "\n")

    metrics_path = out_dir / f"{system_name}_metrics.json"
    metrics_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Export 1-5 author rubric sheet for free-text faithfulness & question usefulness grading
    rubric_path = out_dir / f"{system_name}_rubric.csv"
    with rubric_path.open("w", newline="", encoding="utf-8") as cf:
        writer = csv.writer(cf)
        writer.writerow([
            "case_id",
            "category",
            "query",
            "gold_expected_outcomes",
            "structured_gold_expected_outcomes",
            "selected_factor",
            "clarification_questions",
            "kg_derived_outcomes",
            "outcome_correctness_1_to_5",
            "outcome_review_notes",
            "predicted_answer",
            "citations",
            "faithfulness_1_to_5",
            "question_usefulness_1_to_5",
            "notes",
        ])
        cases_by_id = {c["case_id"]: c for c in cases}
        for p in predictions:
            c = cases_by_id[p.case_id]
            writer.writerow([
                p.case_id,
                c.get("category", ""),
                c.get("query", ""),
                json.dumps(c.get("expected_outcomes", {}), ensure_ascii=False, sort_keys=True),
                json.dumps(c.get("expected_outcomes_structured", {}), ensure_ascii=False, sort_keys=True),
                p.selected_factor or "",
                " | ".join(p.clarification_questions),
                json.dumps(p.post_clarification_outcomes, ensure_ascii=False, sort_keys=True),
                "",
                "",
                p.predicted_answer[:400],
                "; ".join(f"{cit.guideline_id} p.{cit.page_number}" for cit in p.citations),
                "",
                "",
                "",
            ])

    print(f"[eval] {system_name} complete -> {metrics_path}")
    return summary


def main() -> None:
    """Run benchmark evaluation strictly for B5_live."""
    parser = argparse.ArgumentParser(description="Evaluate B5_live on the CKD 48-case benchmark.")
    parser.add_argument("--no-llm", action="store_true", help="Disable LLM verbalization/synthesis (deterministic mode).")
    parser.add_argument("--no-cache", action="store_true", help="Bypass SQLite retrieval/LLM caches.")
    args = parser.parse_args()

    from src.engine.clarifier import run_b5_live_query

    summary = run_evaluation(
        "B5_live",
        lambda query: run_b5_live_query(query, use_llm=not args.no_llm, use_cache=not args.no_cache),
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
