from __future__ import annotations

from collections import Counter
import re
from typing import Any, Optional
from pydantic import BaseModel, Field
from sklearn.metrics import precision_recall_fscore_support

_FACTOR_STOP_WORDS = {
    "a", "an", "and", "already", "factor", "for", "high", "history",
    "in", "is", "low", "of", "on", "or", "patient", "risk", "sign",
    "signs", "status", "the", "use", "with", "urine",
}
_FACTOR_TERM_ALIASES = {"acr": "uacr"}

DISAGREEMENT_LABELS = [
    "No conflict",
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
    case_id: str = ""
    system_name: str
    predicted_answer: str = ""
    predicted_disagreement_type: Optional[str] = None
    predicted_missing_factors: list[str] = Field(default_factory=list)
    selected_factor: Optional[str] = None
    clarification_questions: list[str] = Field(default_factory=list)
    post_clarification_outcomes: dict[str, dict[str, str]] = Field(default_factory=dict)
    conflict_record: dict[str, Any] = Field(default_factory=dict)
    pipeline_diagnostics: dict[str, Any] = Field(default_factory=dict)
    citations: list[CitationRef] = Field(default_factory=list)
    abstained: bool = False
    uncertainty_preserved: bool = False
    decision_sensitivity_score: float = 0.0


def _factor_terms(factor: str) -> set[str]:
    text = factor.lower().replace("_", " ")
    text = re.sub(r"\b(?:kidney|renal)\s+transplant\b", "transplant", text)
    text = re.sub(
        r"\b(?:urine\s+)?(?:albuminuria|albumin(?:\s+to\s+creatinine)?(?:\s+ratio)?)\b",
        "uacr",
        text,
    )
    text = re.sub(r"\bhf\b", "heart failure", text)
    text = re.sub(r"\begfr\s+cr\b", "egfr", text)
    terms = set(re.findall(r"[a-z0-9]+", text))
    terms.discard("serum")
    terms.discard("current")
    normalized_terms = set()
    for term in terms:
        if term.endswith("ilty") and len(term) > 5:
            term = term[:-2]
        elif term.endswith("ies") and len(term) > 4:
            term = term[:-3] + "y"
        normalized_terms.add(term)
    return {
        _FACTOR_TERM_ALIASES.get(term, term)
        for term in normalized_terms
        if term not in _FACTOR_STOP_WORDS
    }


def _factors_match(left: str, right: str) -> bool:
    left_terms = _factor_terms(left)
    right_terms = _factor_terms(right)
    return bool(left_terms and right_terms and (left_terms <= right_terms or right_terms <= left_terms))


def _has_structured_outcome_gold(case: dict) -> bool:
    branches = case.get("expected_outcomes_structured")
    if not isinstance(branches, list) or not branches:
        return False
    valid_statuses = {"APPLICABLE", "NOT_APPLICABLE", "INDETERMINATE"}
    return all(
        isinstance(branch, dict)
        and isinstance(branch.get("answers"), dict)
        and bool(branch["answers"])
        and isinstance(branch.get("recommendation_statuses"), dict)
        and bool(branch["recommendation_statuses"])
        and all(status in valid_statuses for status in branch["recommendation_statuses"].values())
        and isinstance(branch.get("source_refs"), list)
        and bool(branch["source_refs"])
        and branch.get("independently_reviewed") is True
        for branch in branches
    )


def _maximum_factor_matches(gold: list[str], predicted: list[str]) -> int:
    matched_prediction: dict[int, int] = {}

    def assign(gold_index: int, seen: set[int]) -> bool:
        for pred_index, pred_factor in enumerate(predicted):
            if pred_index in seen or not _factors_match(gold[gold_index], pred_factor):
                continue
            seen.add(pred_index)
            if pred_index not in matched_prediction or assign(matched_prediction[pred_index], seen):
                matched_prediction[pred_index] = gold_index
                return True
        return False

    return sum(assign(gold_index, set()) for gold_index in range(len(gold)))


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
        gold_factors = list(dict.fromkeys(c.get("missing_factors") or []))
        predicted_factors = list(dict.fromkeys(p.predicted_missing_factors))
        matches = _maximum_factor_matches(gold_factors, predicted_factors)
        tp += matches
        fp += len(predicted_factors) - matches
        fn += len(gold_factors) - matches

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
    stop = {
        "is", "the", "a", "an", "to", "of", "for", "or", "and", "in",
        "what", "are", "does", "do", "patient", "patients", "current",
        "specifically", "relative", "determine", "whether", "applies",
    }
    ptoks = {t for t in re.findall(r"[a-z0-9]+", pred_q.lower()) if t not in stop}
    gtoks = {t for t in re.findall(r"[a-z0-9]+", gold_q.lower()) if t not in stop}
    if not ptoks or not gtoks:
        return 0.0
    overlap = len(ptoks & gtoks)
    p = overlap / len(ptoks)
    r = overlap / len(gtoks)
    return (2 * p * r / (p + r)) if (p + r) else 0.0


def compute_clarification_metrics(preds: list[SystemPrediction], cases_by_id: dict[str, dict]) -> dict:
    should_ask_tp = should_ask_fp = should_ask_fn = 0
    q_counts: list[int] = []
    q_match_scores: list[float] = []
    selected_factor_hits = selected_factor_total = 0
    question_factor_aligned = question_factor_total = 0
    outcome_case_count = 0
    outcome_count = 0
    clarification_gold_cases = 0
    structured_outcome_gold_cases = 0

    for p in preds:
        c = cases_by_id.get(p.case_id)
        if not c:
            continue
        if c.get("requires_clarification") and c.get("expected_outcomes"):
            clarification_gold_cases += 1
            if _has_structured_outcome_gold(c):
                structured_outcome_gold_cases += 1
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
            if gold_ask and c.get("minimal_clarification_question"):
                q_match_scores.append(_question_token_f1(p.clarification_questions[0], c["minimal_clarification_question"]))
            if gold_ask and p.selected_factor:
                selected_factor_total += 1
                gold_factors = c.get("missing_factors") or []
                if any(_factors_match(p.selected_factor, factor) for factor in gold_factors):
                    selected_factor_hits += 1
            if p.selected_factor and p.clarification_questions:
                question_factor_total += 1
                if _factor_terms(p.selected_factor) <= _factor_terms(p.clarification_questions[0]):
                    question_factor_aligned += 1
            if p.post_clarification_outcomes:
                outcome_case_count += 1
                outcome_count += len(p.post_clarification_outcomes)

    ask_prec = should_ask_tp / (should_ask_tp + should_ask_fp) if (should_ask_tp + should_ask_fp) else 0.0
    ask_rec = should_ask_tp / (should_ask_tp + should_ask_fn) if (should_ask_tp + should_ask_fn) else 0.0
    return {
        "ask_precision": round(ask_prec, 4),
        "ask_recall": round(ask_rec, 4),
        "avg_questions_when_asked": round(sum(q_counts) / len(q_counts), 4) if q_counts else 0.0,
        "question_lexical_overlap_f1": round(sum(q_match_scores) / len(q_match_scores), 4) if q_match_scores else 0.0,
        "selected_factor_gold_match_rate": round(selected_factor_hits / selected_factor_total, 4) if selected_factor_total else 0.0,
        "kg_diagnostics": {
            "question_factor_alignment_rate": round(
                question_factor_aligned / question_factor_total, 4
            ) if question_factor_total else 0.0,
            "outcome_prediction_coverage": round(outcome_case_count / len(q_counts), 4) if q_counts else 0.0,
            "average_outcome_scenarios": round(outcome_count / outcome_case_count, 4) if outcome_case_count else 0.0,
        },
        "kg_outcome_evaluation": {
            "status": "not_scored",
            "clarification_cases_with_text_gold": clarification_gold_cases,
            "clarification_cases_with_independently_reviewed_structured_gold": structured_outcome_gold_cases,
            "independently_reviewed_structured_gold_coverage": round(
                structured_outcome_gold_cases / clarification_gold_cases, 4
            ) if clarification_gold_cases else 0.0,
            "reason": (
                "No outcome-accuracy scorer is implemented. KG-derived statuses are predictions, not gold; "
                "coverage is not accuracy, and any structured gold must be independently reviewed."
            ),
        },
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
        "citation_cases": cite_total,
        "citation_correctness": round(cite_hits / cite_total, 4) if cite_total else 0.0,
        "abstention_cases": abstain_total,
        "appropriate_abstentions": abstain_hits,
        "appropriate_abstention_rate": round(abstain_hits / abstain_total, 4) if abstain_total else 0.0,
        "genuine_disagreement_cases": genuine_total,
        "false_resolutions": false_resolutions,
        "false_resolution_rate": round(false_resolutions / genuine_total, 4) if genuine_total else 0.0,
    }


def evaluate_predictions(preds: list[SystemPrediction], cases: list[dict]) -> dict:
    cases_by_id = {c["case_id"]: c for c in cases}
    clar = compute_clarification_metrics(preds, cases_by_id)
    kg_diagnostics = clar.pop("kg_diagnostics")
    safety = compute_citation_and_safety_metrics(preds, cases_by_id)
    diagnostic_routes: Counter[str] = Counter()
    retrieval_abstain_reasons: Counter[str] = Counter()
    selection_reasons: Counter[str] = Counter()
    classification_abstain_reasons: Counter[str] = Counter()
    instrumented_cases = 0
    for prediction in preds:
        diagnostics = prediction.pipeline_diagnostics
        if not diagnostics:
            continue
        instrumented_cases += 1
        route = diagnostics.get("route")
        if route:
            diagnostic_routes[str(route)] += 1
        for reason in diagnostics.get("retrieval", {}).get("abstain_reasons", []):
            retrieval_abstain_reasons[str(reason)] += 1
        selection_reason = diagnostics.get("conflict_selection", {}).get("reason")
        if selection_reason:
            selection_reasons[str(selection_reason)] += 1
        abstain_reason = diagnostics.get("classification", {}).get("abstain_reason")
        if abstain_reason:
            classification_abstain_reasons[str(abstain_reason)] += 1
    return {
        "total_cases": len(preds),
        "pipeline_diagnostics": {
            "instrumented_cases": instrumented_cases,
            "route_counts": dict(sorted(diagnostic_routes.items())),
            "retrieval_abstain_reasons": dict(sorted(retrieval_abstain_reasons.items())),
            "conflict_selection_reasons": dict(sorted(selection_reasons.items())),
            "classification_abstain_reasons": dict(sorted(classification_abstain_reasons.items())),
        },
        "conflict_classification": compute_conflict_metrics(preds, cases_by_id),
        "missing_factors": compute_missing_factor_metrics(preds, cases_by_id),
        "clarification": clar,
        "kg_diagnostics": kg_diagnostics,
        "grounding_and_safety": safety,
    }
