from __future__ import annotations

from typing import Callable

from src.baselines.b1_dense_rag import run_b1_dense_rag
from src.baselines.b2_prompted_rag import run_b2_prompted_rag
from src.engine.clarifier import run_b5_live_query
from src.eval.metrics import SystemPrediction
from src.eval.runner import load_benchmark, run_evaluation


def _extract_row(system_name: str, summary: dict) -> dict[str, str]:
    conf = summary.get("conflict_classification", {})
    per_f1 = conf.get("per_class_f1", {})
    mf = summary.get("missing_factors", {})
    clar = summary.get("clarification", {})
    safety = summary.get("grounding_and_safety", {})
    return {
        "system": system_name,
        "conflict_macro_f1": f"{conf.get('macro_f1', 0.0):.4f}",
        "context_diff_f1": f"{per_f1.get('Context difference', 0.0):.4f}",
        "missing_factor_f1": f"{mf.get('f1', 0.0):.4f}",
        "ask_precision": f"{clar.get('ask_precision', 0.0):.4f}",
        "ask_recall": f"{clar.get('ask_recall', 0.0):.4f}",
        "citation_correctness": f"{safety.get('citation_correctness', 0.0):.4f}",
        "appropriate_abstention_rate": f"{safety.get('appropriate_abstention_rate', 0.0):.4f}",
        "false_resolution_rate": f"{safety.get('false_resolution_rate', 0.0):.4f}",
    }


def format_comparison_table(rows: list[dict[str, str]]) -> str:
    cols = [
        "system",
        "conflict_macro_f1",
        "context_diff_f1",
        "missing_factor_f1",
        "ask_precision",
        "ask_recall",
        "citation_correctness",
        "appropriate_abstention_rate",
        "false_resolution_rate",
    ]
    header = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join("---" for _ in cols) + " |"
    lines = [header, sep]
    for row in rows:
        lines.append("| " + " | ".join(row[c] for c in cols) + " |")
    return "\n".join(lines)


def compare_all_systems(use_llm_for_b5: bool = True) -> tuple[dict[str, dict], str]:
    cases = load_benchmark()
    systems: list[tuple[str, Callable[[str], SystemPrediction]]] = [
        ("B1_dense_rag", run_b1_dense_rag),
        ("B2_prompted_rag", run_b2_prompted_rag),
        ("B5_live", lambda q: run_b5_live_query(q, use_llm=use_llm_for_b5)),
    ]
    summaries: dict[str, dict] = {}
    rows: list[dict[str, str]] = []
    for name, fn in systems:
        summary = run_evaluation(name, fn, cases=cases)
        summaries[name] = summary
        rows.append(_extract_row(name, summary))
    table = format_comparison_table(rows)
    return summaries, table


if __name__ == "__main__":
    _, markdown_table = compare_all_systems(use_llm_for_b5=True)
    print("\n" + markdown_table)
