from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Callable
from tqdm import tqdm

from src.eval.metrics import SystemPrediction, evaluate_predictions

ROOT = Path(__file__).resolve().parents[2]
BENCHMARK_PATH = ROOT / "data" / "benchmark_48.json"
EVAL_OUT_DIR = ROOT / "data" / "eval_results"


def load_benchmark(path: Path = BENCHMARK_PATH) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["cases"]


def run_evaluation(
    system_name: str,
    system_fn: Callable[[dict], SystemPrediction],
    cases: list[dict] | None = None,
    out_dir: Path = EVAL_OUT_DIR,
) -> dict:
    if cases is None:
        cases = load_benchmark()

    out_dir.mkdir(parents=True, exist_ok=True)
    predictions: list[SystemPrediction] = []

    for case in tqdm(cases, desc=f"[eval] {system_name}", unit="case"):
        pred = system_fn(case)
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
            "clarification_questions",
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
                " | ".join(p.clarification_questions),
                p.predicted_answer[:400],
                "; ".join(f"{cit.guideline_id} p.{cit.page_number}" for cit in p.citations),
                "",
                "",
                "",
            ])

    print(f"[eval] {system_name} complete -> {metrics_path}")
    return summary
