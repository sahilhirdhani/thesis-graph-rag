from __future__ import annotations

from pathlib import Path

from src.engine.clarifier import (
    re_evaluate_after_answer,
    select_decisive_factor,
    verbalize_question,
)
from src.engine.conflict import (
    PatientProfile,
    classify_disagreement,
    evaluate_condition,
    evaluate_recommendation,
)
from src.eval.metrics import CitationRef, SystemPrediction, evaluate_predictions
from src.eval.runner import run_evaluation


def test_three_valued_patient_logic_and_evaluation():
    profile = PatientProfile(known={"egfr": 25}, unknown={"uacr"}, conflicting={"bp": [115, 145]})
    c_sat = {"factor_id": "FACTOR_egfr", "operator": ">=", "normalized_value": "20", "role": "inclusion"}
    c_unk = {"factor_id": "FACTOR_uacr", "operator": ">=", "normalized_value": "30", "role": "inclusion"}
    c_excl = {"factor_id": "FACTOR_egfr", "operator": "<", "normalized_value": "30", "role": "exclusion"}

    assert evaluate_condition(c_sat, profile) == "SATISFIED"
    assert evaluate_condition(c_unk, profile) == "UNKNOWN"
    assert evaluate_recommendation([c_sat, c_unk], profile) == "INDETERMINATE"
    assert evaluate_recommendation([c_sat, c_excl], profile) == "NOT_APPLICABLE"


def test_classify_disagreement_all_five_and_abstain():
    ga = {"guideline_id": "KDIGO_2024", "organization": "KDIGO", "version": "2024", "jurisdiction": "International", "care_setting": "General"}
    gb = {"guideline_id": "NICE_NG203", "organization": "NICE", "version": "NG203", "jurisdiction": "UK", "care_setting": "General"}

    # Abstain when passage_id missing
    res_abs = classify_disagreement({"passage_id": ""}, [], ga, None, {"passage_id": "p2"}, [], gb, None)
    assert res_abs.disagreement_type == "ABSTAIN"

    # Temporal
    res_tmp = classify_disagreement({"passage_id": "p1"}, [], ga, None, {"passage_id": "p2"}, [], gb, None, supersedes_edge=True)
    assert res_tmp.disagreement_type == "Temporal difference"

    # Applicability
    ca = [{"factor_id": "FACTOR_egfr", "operator": ">=", "normalized_value": "20", "role": "inclusion"}]
    cb = [{"factor_id": "FACTOR_egfr", "operator": "<", "normalized_value": "20", "role": "inclusion"}]
    res_app = classify_disagreement({"passage_id": "p1"}, ca, ga, None, {"passage_id": "p2"}, cb, gb, None)
    assert res_app.disagreement_type == "Applicability difference"
    assert "egfr" in res_app.differentiating_factors

    # Genuine disagreement
    res_gen = classify_disagreement(
        {"passage_id": "p1", "direction": "recommend", "strength": "2C"}, [], ga, {"certainty": "Low"},
        {"passage_id": "p2", "direction": "against", "strength": "2C"}, [], ga, {"certainty": "Low"},
    )
    assert res_gen.disagreement_type == "Genuine disagreement"


def test_select_decisive_factor_prunes_non_decisive():
    rec_a = {"rec_id": "REC_A", "action": "Start SGLT2i", "source_ref": "ADA p.2"}
    rec_b = {"rec_id": "REC_B", "action": "Avoid SGLT2i", "source_ref": "NICE p.33"}
    conds_a = [{"factor_id": "FACTOR_egfr", "operator": ">=", "normalized_value": "20", "role": "inclusion", "normalized_unit": "mL/min/1.73m2"}]
    conds_b = [{"factor_id": "FACTOR_egfr", "operator": "<", "normalized_value": "20", "role": "inclusion", "normalized_unit": "mL/min/1.73m2"}]

    # Add a useless condition that is identical / non-discriminating
    useless_cond = {"factor_id": "FACTOR_age", "operator": ">=", "normalized_value": "18", "role": "inclusion"}
    profile = PatientProfile(known={}, unknown={"egfr", "age"})

    decision = select_decisive_factor(
        [(rec_a, conds_a + [useless_cond]), (rec_b, conds_b + [useless_cond])],
        conds_a + conds_b,
        profile,
    )
    assert decision.is_decisive is True
    assert decision.selected_factor == "egfr"
    q = verbalize_question(decision.selected_factor, decision.threshold_hint, "Should SGLT2i be started?", use_llm=False)
    assert "egfr" in q.lower()


def test_re_evaluate_preserves_genuine_uncertainty():
    rec_a = {"rec_id": "R1", "action": "0.8 g/kg", "source_ref": "KDIGO p.42"}
    rec_b = {"rec_id": "R2", "action": "No low protein", "source_ref": "NICE p.24"}
    out = re_evaluate_after_answer([(rec_a, []), (rec_b, [])], PatientProfile(), "frailty", "false", conflict_type="Genuine disagreement")
    assert out["uncertainty_preserved"] is True


def test_eval_metrics_and_runner(tmp_path: Path):
    cases = [
        {"case_id": "C1", "disagreement_type": "Applicability difference", "missing_factors": ["eGFR"], "requires_clarification": True, "guideline_a": {"id": "ADA_2025", "page": 2}, "guideline_b": {"id": "NICE_NG203", "page": 33}},
        {"case_id": "C2", "disagreement_type": "Genuine disagreement", "missing_factors": [], "requires_clarification": False, "guideline_a": {"id": "KDIGO_2024", "page": 42}, "guideline_b": {"id": "NICE_NG203", "page": 24}},
        {"case_id": "C3", "disagreement_type": "ABSTAIN", "missing_factors": [], "requires_clarification": False},
    ]

    def dummy_sys(c: dict) -> SystemPrediction:
        if c["case_id"] == "C1":
            return SystemPrediction(
                case_id="C1",
                system_name="TEST",
                predicted_disagreement_type="Applicability difference",
                predicted_missing_factors=["eGFR"],
                clarification_questions=["What is eGFR?"],
                citations=[CitationRef(guideline_id="ADA_2025", page_number=2)],
            )
        if c["case_id"] == "C2":
            return SystemPrediction(
                case_id="C2",
                system_name="TEST",
                predicted_disagreement_type="Genuine disagreement",
                citations=[CitationRef(guideline_id="KDIGO_2024", page_number=42)],
                uncertainty_preserved=True,
            )
        return SystemPrediction(case_id="C3", system_name="TEST", predicted_disagreement_type="ABSTAIN", abstained=True)

    summary = run_evaluation("TEST", dummy_sys, cases=cases, out_dir=tmp_path)
    assert summary["conflict_classification"]["accuracy"] == 1.0
    assert summary["missing_factors"]["f1"] == 1.0
    assert summary["grounding_and_safety"]["appropriate_abstention_rate"] == 1.0
    assert summary["grounding_and_safety"]["false_resolution_rate"] == 0.0
    assert (tmp_path / "TEST_rubric.csv").exists()
