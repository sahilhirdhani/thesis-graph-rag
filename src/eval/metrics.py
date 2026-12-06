from __future__ import annotations

from typing import Optional
from pydantic import BaseModel, Field
from sklearn.metrics import precision_recall_fscore_support

FACTOR_NORM = {
    "uacr": "uacr",
    "acr": "uacr",
    "egfr": "egfr",
    "egfr_cr": "egfr",
    "serum_potassium": "serum_potassium",
    "potassium": "serum_potassium",
    "diabetes_status": "diabetes_type",
    "diabetes_type": "diabetes_type",
    "frailty_or_metabolic_instability": "frailty",
    "frailty_or_fall_risk": "frailty",
    "dialysis_or_transplant_status": "dialysis",
    "pregnancy_status": "pregnancy",
}

DISAGREEMENT_LABELS = [
    "Applicability difference",
    "Evidence difference",
    "Context difference",
    "Temporal difference",
    "Genuine disagreement",
    "ABSTAIN",
]


class CitationRef(BaseModel):
    guideline_id: str
    page_number: Optional[int] = None
    section: str = ""
    passage_id: str = ""


class SystemPrediction(BaseModel):
    case_id: str
    system_name: str
    predicted_answer: str = ""
    predicted_disagreement_type: Optional[str] = None
    predicted_missing_factors: list[str] = Field(default_factory=list)
    clarification_questions: list[str] = Field(default_factory=list)
    post_clarification_outcomes: dict[str, str] = Field(default_factory=dict)
    citations: list[CitationRef] = Field(default_factory=list)
    abstained: bool = False
    uncertainty_preserved: bool = False
    is_non_decisive_question: bool = False


def _norm_factor(f: str) -> str:
    key = f.strip().lower().replace(" ", "_")
    return FACTOR_NORM.get(key, key)


def compute_conflict_metrics(preds: list[SystemPrediction], cases_by_id: dict[str, dict]) -> dict:
    y_true: list[str] = []
    y_pred: list[str] = []

    for p in preds:
        c = cases_by_id.get(p.case_id)
        if not c or "disagreement_type" not in c:
            continue
        y_true.append(c["disagreement_type"])
        y_pred.append(p.predicted_disagreement_type or "NONE")

    if not y_true:
        return {"count": 0, "macro_f1": 0.0, "accuracy": 0.0}

    labels = [lbl for lbl in DISAGREEMENT_LABELS if lbl in set(y_true) | set(y_pred)]
    prec, rec, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, average="macro", zero_division=0
    )
    _, _, per_f1, support = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, average=None, zero_division=0
    )
    acc = sum(1 for t, pr in zip(y_true, y_pred) if t == pr) / len(y_true)
    return {
        "count": len(y_true),
        "accuracy": round(acc, 4),
        "macro_precision": round(float(prec), 4),
        "macro_recall": round(float(rec), 4),
        "macro_f1": round(float(f1), 4),
        "per_class_f1": {lbl: round(float(val), 4) for lbl, val in zip(labels, per_f1)},
        "per_class_support": {lbl: int(s) for lbl, s in zip(labels, support)},
    }


def compute_missing_factor_metrics(preds: list[SystemPrediction], cases_by_id: dict[str, dict]) -> dict:
    tp = fp = fn = 0
    for p in preds:
        c = cases_by_id.get(p.case_id)
        if not c or not c.get("requires_clarification", False):
            continue
        gold_set = {_norm_factor(f) for f in c.get("missing_factors", [])}
        pred_set = {_norm_factor(f) for f in p.predicted_missing_factors}
        tp += len(gold_set & pred_set)
        fp += len(pred_set - gold_set)
        fn += len(gold_set - pred_set)

    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "precision": round(prec, 4),
        "recall": round(rec, 4),
        "f1": round(f1, 4),
    }


def _question_token_f1(pred_q: str, gold_q: str) -> float:
    stop = {"is", "the", "a", "an", "to", "of", "for", "or", "and", "in", "what", "are", "does", "do", "patient", "patient's", "current", "specifically", "relative"}
    ptoks = {t for t in pred_q.lower().replace("?", "").split() if t not in stop}
    gtoks = {t for t in gold_q.lower().replace("?", "").split() if t not in stop}
    if not ptoks or not gtoks:
        return 0.0
    overlap = len(ptoks & gtoks)
    p = overlap / len(ptoks)
    r = overlap / len(gtoks)
    return (2 * p * r / (p + r)) if (p + r) else 0.0


def compute_clarification_metrics(preds: list[SystemPrediction], cases_by_id: dict[str, dict]) -> dict:
    should_ask_tp = should_ask_fp = should_ask_fn = 0
    q_counts: list[int] = []
    non_decisive_count = 0
    q_match_scores: list[float] = []

    for p in preds:
        c = cases_by_id.get(p.case_id)
        if not c:
            continue
        gold_ask = bool(c.get("requires_clarification", False))
        did_ask = len(p.clarification_questions) > 0
        if gold_ask and did_ask:
            should_ask_tp += 1
        elif not gold_ask and did_ask:
            should_ask_fp += 1
        elif gold_ask and not did_ask:
            should_ask_fn += 1

        if did_ask:
            q_counts.append(len(p.clarification_questions))
            if p.is_non_decisive_question:
                non_decisive_count += 1
            if gold_ask and c.get("minimal_clarification_question"):
                q_match_scores.append(_question_token_f1(p.clarification_questions[0], c["minimal_clarification_question"]))

    ask_prec = should_ask_tp / (should_ask_tp + should_ask_fp) if (should_ask_tp + should_ask_fp) else 0.0
    ask_rec = should_ask_tp / (should_ask_tp + should_ask_fn) if (should_ask_tp + should_ask_fn) else 0.0
    return {
        "ask_precision": round(ask_prec, 4),
        "ask_recall": round(ask_rec, 4),
        "avg_questions_when_asked": round(sum(q_counts) / len(q_counts), 4) if q_counts else 0.0,
        "non_decisive_question_rate": round(non_decisive_count / len(q_counts), 4) if q_counts else 0.0,
        "question_vs_gold_f1": round(sum(q_match_scores) / len(q_match_scores), 4) if q_match_scores else 0.0,
    }


def compute_citation_and_safety_metrics(preds: list[SystemPrediction], cases_by_id: dict[str, dict]) -> dict:
    cite_total = cite_hits = 0
    abstain_total = abstain_hits = 0
    genuine_total = false_resolutions = 0

    for p in preds:
        c = cases_by_id.get(p.case_id)
        if not c:
            continue

        dtype = c.get("disagreement_type")
        if dtype == "ABSTAIN":
            abstain_total += 1
            if p.abstained or p.predicted_disagreement_type == "ABSTAIN":
                abstain_hits += 1
            continue

        if dtype == "Genuine disagreement":
            genuine_total += 1
            if not p.uncertainty_preserved:
                false_resolutions += 1

        expected_pairs: set[tuple[str, Optional[int]]] = set()
        if "guideline" in c:
            expected_pairs.add((c["guideline"], c.get("page")))
        for k in ("guideline_a", "guideline_b"):
            if k in c and c[k]:
                expected_pairs.add((c[k]["id"], c[k].get("page")))

        if expected_pairs:
            cite_total += 1
            pred_guidelines = {cit.guideline_id for cit in p.citations}
            pred_pairs = {(cit.guideline_id, cit.page_number) for cit in p.citations}
            if (expected_pairs & pred_pairs) or all(g in pred_guidelines for g, _ in expected_pairs):
                cite_hits += 1

    return {
        "citation_correctness": round(cite_hits / cite_total, 4) if cite_total else 0.0,
        "appropriate_abstention_rate": round(abstain_hits / abstain_total, 4) if abstain_total else 0.0,
        "false_resolution_rate": round(false_resolutions / genuine_total, 4) if genuine_total else 0.0,
    }


def evaluate_predictions(preds: list[SystemPrediction], cases: list[dict]) -> dict:
    cases_by_id = {c["case_id"]: c for c in cases}
    return {
        "total_cases": len(preds),
        "conflict_classification": compute_conflict_metrics(preds, cases_by_id),
        "missing_factors": compute_missing_factor_metrics(preds, cases_by_id),
        "clarification": compute_clarification_metrics(preds, cases_by_id),
        "grounding_and_safety": compute_citation_and_safety_metrics(preds, cases_by_id),
    }
