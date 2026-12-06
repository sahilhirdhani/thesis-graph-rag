from __future__ import annotations

from pathlib import Path

import pytest

from src.engine.clarifier import (
    ClarificationSessionState,
    _derive_kg_post_clarification_outcomes,
    continue_after_clarification,
    generate_factor_probes,
    re_evaluate_after_answer,
    run_b5_live_query,
    select_decisive_factor,
    parse_patient_profile_from_query,
    verbalize_question,
    _score_conflict_relevance,
)
from src.engine.conflict import (
    PatientProfile,
    _condition_has_source_support,
    classify_disagreement,
    evaluate_condition,
    evaluate_recommendation,
    normalize_boolean_value,
)
from src.eval.metrics import CitationRef, SystemPrediction, evaluate_predictions
from src.eval.runner import run_evaluation
from src.engine.clarifier import _parse_user_answer
from src.ingest.knowledge_extractor import validate_provenance
from src.kg.schema import ConditionNode, SourcePassageNode


def test_three_valued_patient_logic_and_evaluation():
    profile = PatientProfile(known={"egfr": 25}, unknown={"uacr"}, conflicting={"bp": [115, 145]})
    c_sat = {"factor_id": "FACTOR_egfr", "operator": ">=", "normalized_value": "20", "role": "inclusion"}
    c_unk = {"factor_id": "FACTOR_uacr", "operator": ">=", "normalized_value": "30", "role": "inclusion"}
    c_excl = {"factor_id": "FACTOR_egfr", "operator": "<", "normalized_value": "30", "role": "exclusion"}

    assert evaluate_condition(c_sat, profile) == "SATISFIED"
    assert evaluate_condition(c_unk, profile) == "UNKNOWN"
    assert evaluate_recommendation([c_sat, c_unk], profile) == "INDETERMINATE"
    assert evaluate_recommendation([c_sat, c_excl], profile) == "NOT_APPLICABLE"


def test_recommendation_evaluation_honors_kg_or_groups():
    conditions = [
        {
            "factor_id": "FACTOR_egfr",
            "operator": ">=",
            "normalized_value": "20",
            "role": "inclusion",
            "group_id": "root",
            "logic_group": "AND",
        },
        {
            "factor_id": "FACTOR_uacr",
            "operator": ">=",
            "normalized_value": "30",
            "role": "inclusion",
            "group_id": "albumin_or_hf",
            "parent_group_id": "root",
            "logic_group": "OR",
        },
        {
            "factor_id": "FACTOR_heart_failure",
            "operator": "==",
            "normalized_value": "true",
            "role": "inclusion",
            "group_id": "albumin_or_hf",
            "parent_group_id": "root",
            "logic_group": "OR",
        },
    ]

    profile = PatientProfile(known={"egfr": 25, "uacr": 10, "heart_failure": "true"})
    assert evaluate_recommendation(conditions, profile) == "APPLICABLE"


def test_nested_empty_parent_group_evaluates_nested_or_branches():
    conditions = [
        {"factor_id": "FACTOR_ckd", "operator": "==", "value": "true", "role": "inclusion", "group_id": "g1", "parent_group_id": "root", "logic_group": "OR"},
        {"factor_id": "FACTOR_heart_failure", "operator": "==", "value": "true", "role": "inclusion", "group_id": "g1", "parent_group_id": "root", "logic_group": "OR"},
        {"factor_id": "FACTOR_diabetes_type", "operator": "==", "value": "T2D", "role": "inclusion", "group_id": "g2", "parent_group_id": "root", "logic_group": "OR"},
        {"factor_id": "FACTOR_hypertension", "operator": "==", "value": "true", "role": "inclusion", "group_id": "g2", "parent_group_id": "root", "logic_group": "OR"},
    ]
    profile = PatientProfile(known={
        "ckd": "no",
        "heart_failure": "yes",
        "diabetes_type": "none",
        "hypertension": "true",
    })

    assert evaluate_recommendation(conditions, profile) == "APPLICABLE"


def test_shared_boolean_normalization_handles_yes_no_and_clinical_markers():
    for value in ("yes", "Y", "present", "positive", True, 1):
        assert normalize_boolean_value(value) == "true"
    for value in ("no", "N", "absent", "negative", False, 0):
        assert normalize_boolean_value(value) == "false"

    condition = {"factor_id": "FACTOR_pregnancy", "operator": "==", "value": "yes"}
    assert evaluate_condition(condition, PatientProfile(known={"pregnancy": "true"})) == "SATISFIED"
    assert _parse_user_answer("pregnancy", "present", [condition]) == (True, "true", "")


def test_query_parser_preserves_explicit_negative_hypertension():
    profile = parse_patient_profile_from_query("An adult with CKD and no hypertension asks about therapy.")
    assert "hypertension" not in profile.known


def test_between_with_units_and_answer_units_are_parsed():
    condition = {
        "factor_id": "FACTOR_uacr",
        "operator": "between",
        "value": "30-300 mg/g",
        "normalized_value": "3.4-33.9",
        "normalized_unit": "mg/mmol",
        "role": "inclusion",
    }
    assert evaluate_condition(condition, PatientProfile(known={"uacr": 10})) == "SATISFIED"

    ok, parsed, error = _parse_user_answer("uacr", "30 mg/g", [condition])
    assert ok is True
    assert parsed == pytest.approx(30 / 8.84)
    assert error == ""


def test_numeric_context_target_is_not_a_patient_fact_to_clarify():
    rec_a = {"rec_id": "KDIGO"}
    rec_b = {"rec_id": "NICE"}
    conditions_a = [{
        "factor_id": "FACTOR_sbp",
        "attribute": "SBP",
        "operator": "<",
        "normalized_value": "120",
        "role": "context",
    }]
    conditions_b = conditions_a + [{
        "factor_id": "FACTOR_uacr",
        "attribute": "uACR",
        "operator": "<",
        "normalized_value": "70",
        "role": "inclusion",
    }]
    profile = PatientProfile()
    decision = select_decisive_factor(
        [(rec_a, conditions_a), (rec_b, conditions_b)],
        conditions_a + conditions_b,
        profile,
    )
    assert decision.selected_factor == "uacr"


def test_context_condition_does_not_gate_recommendation_applicability():
    conditions = [
        {
            "factor_id": "FACTOR_frailty",
            "operator": "==",
            "normalized_value": "true",
            "role": "context",
        },
        {
            "factor_id": "FACTOR_egfr",
            "operator": ">=",
            "normalized_value": "20",
            "role": "inclusion",
        },
    ]
    profile = PatientProfile(known={"frailty": "false", "egfr": 30})

    assert evaluate_recommendation(conditions, profile) == "APPLICABLE"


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
    ca = [{
        "factor_id": "FACTOR_egfr", "attribute": "eGFR", "operator": ">=",
        "value": "20", "normalized_value": "20", "role": "inclusion",
        "passage_id": "p1", "source_ref": "ADA p.2",
        "condition_source_text": "Start treatment when eGFR is at least 20.",
    }]
    cb = [{
        "factor_id": "FACTOR_egfr", "attribute": "eGFR", "operator": "<",
        "value": "20", "normalized_value": "20", "role": "inclusion",
        "passage_id": "p2", "source_ref": "NICE p.3",
        "condition_source_text": "Avoid treatment when eGFR is below 20.",
    }]
    res_app = classify_disagreement({"passage_id": "p1"}, ca, ga, None, {"passage_id": "p2"}, cb, gb, None)
    assert res_app.disagreement_type == "Applicability difference"
    assert "egfr" in res_app.differentiating_factors

    # Genuine disagreement
    res_gen = classify_disagreement(
        {"passage_id": "p1", "direction": "recommend", "strength": "2C"}, [], ga, {"certainty": "Low"},
        {"passage_id": "p2", "direction": "against", "strength": "2C"}, [], ga, {"certainty": "Low"},
    )
    assert res_gen.disagreement_type == "Genuine disagreement"


def test_conflict_classification_requires_actual_overlap_for_opposing_rules():
    ga = {"guideline_id": "G1", "organization": "Org1", "version": "2024", "jurisdiction": "A", "care_setting": "General"}
    gb = {"guideline_id": "G2", "organization": "Org2", "version": "2025", "jurisdiction": "B", "care_setting": "General"}
    rec_a = {"rec_id": "R1", "passage_id": "p1", "direction": "recommend"}
    rec_b = {"rec_id": "R2", "passage_id": "p2", "direction": "against"}
    cond_a = [{
        "factor_id": "FACTOR_egfr", "attribute": "eGFR", "operator": ">=",
        "value": "20", "normalized_value": "20", "role": "inclusion",
        "passage_id": "p1", "source_ref": "G1 p.1", "condition_source_text": "Recommend when eGFR is at least 20.",
    }]
    cond_b = [{
        "factor_id": "FACTOR_egfr", "attribute": "eGFR", "operator": "<",
        "value": "30", "normalized_value": "30", "role": "inclusion",
        "passage_id": "p2", "source_ref": "G2 p.2", "condition_source_text": "Against when eGFR is below 30.",
    }]

    result = classify_disagreement(rec_a, cond_a, ga, None, rec_b, cond_b, gb, None)
    assert result.disagreement_type == "Genuine disagreement"
    assert result.recommendation_ids == ["R1", "R2"]
    assert result.condition_ids == []
    assert set(result.passage_ids) == {"p1", "p2"}

    cond_b[0].update(value="10", normalized_value="10", condition_source_text="Against when eGFR is below 10.")
    disjoint = classify_disagreement(rec_a, cond_a, ga, None, rec_b, cond_b, gb, None)
    assert disjoint.disagreement_type == "Applicability difference"


def test_conflict_classification_abstains_when_overlap_cannot_be_bounded():
    guidance = {"guideline_id": "G", "organization": "Org", "version": "1", "jurisdiction": "A", "care_setting": "General"}
    rec_a = {"rec_id": "R1", "passage_id": "p1", "direction": "recommend"}
    rec_b = {"rec_id": "R2", "passage_id": "p2", "direction": "against"}
    conditions_a = []
    conditions_b = []
    for index in range(13):
        factor = f"FACTOR_trait_{index}"
        conditions_a.append({
            "factor_id": factor, "operator": "==", "value": "present", "role": "inclusion",
            "passage_id": "p1", "source_ref": "G p.1",
            "condition_source_text": f"Recommend for trait {index} when present.",
        })
        conditions_b.append({
            "factor_id": factor, "operator": "==", "value": "absent", "role": "inclusion",
            "passage_id": "p2", "source_ref": "G p.2",
            "condition_source_text": f"Against for trait {index} when absent.",
        })

    result = classify_disagreement(
        rec_a, conditions_a, guidance, None,
        rec_b, conditions_b, {**guidance, "guideline_id": "G2"}, None,
    )

    assert result.disagreement_type == "ABSTAIN"


def test_source_support_checks_boolean_polarity():
    condition = {
        "factor_id": "FACTOR_hypertension",
        "value": "yes",
        "passage_id": "p1",
        "source_ref": "G p.1",
        "condition_source_text": "Use this treatment in patients with hypertension.",
    }

    assert _condition_has_source_support(condition)
    assert not _condition_has_source_support({
        **condition,
        "value": "no",
    })
    assert _condition_has_source_support({
        **condition,
        "value": "no",
        "condition_source_text": "Use this treatment in patients without hypertension.",
    })

    assert _condition_has_source_support({
        "factor_id": "FACTOR_sbp",
        "factor_name": "Systolic blood pressure",
        "attribute": "SBP",
        "operator": "<",
        "value": "120",
        "passage_id": "p2",
        "source_ref": "G p.2",
        "condition_source_text": "Treat to a target systolic blood pressure below 120.",
    })


def test_ingestion_rejects_conditions_not_supported_by_their_passage():
    passage = SourcePassageNode(
        passage_id="p1",
        guideline_id="G",
        verbatim_text="Continue treatment even if eGFR falls below 20.",
        page_number=1,
        source_ref="G p.1",
    )
    unrelated_condition = ConditionNode(
        cond_id="c1",
        role="context",
        attribute="frailty",
        factor_id="FACTOR_frailty",
        operator="==",
        value="true",
        passage_id="p1",
        page_number=1,
        source_ref="G p.1",
    )

    _, accepted, rejected = validate_provenance(None, [unrelated_condition], passage)

    assert accepted == []
    assert rejected[0]["reason"] == "factor_not_found_in_source"

    systolic_condition = ConditionNode(
        cond_id="c2",
        role="context",
        attribute="SBP",
        factor_id="FACTOR_sbp",
        operator="<",
        value="120",
        unit="mmHg",
        passage_id="p2",
        page_number=2,
        source_ref="G p.2",
    )
    systolic_passage = passage.model_copy(update={
        "passage_id": "p2",
        "page_number": 2,
        "source_ref": "G p.2",
        "verbatim_text": "Treat to a target systolic blood pressure below 120.",
    })

    _, accepted, rejected = validate_provenance(None, [systolic_condition], systolic_passage)

    assert len(accepted) == 1
    assert rejected == []


def test_conflict_classification_normalizes_numeric_values_and_temporal_edges():
    ga = {"guideline_id": "KDIGO_CKD", "organization": "KDIGO", "version": "9", "jurisdiction": "International", "care_setting": "General"}
    gb = {"guideline_id": "KDIGO_DIABETES", "organization": "KDIGO", "version": "10", "jurisdiction": "International", "care_setting": "General"}
    rec_a = {"rec_id": "R1", "passage_id": "p1", "direction": "recommend"}
    rec_b = {"rec_id": "R2", "passage_id": "p2", "direction": "recommend"}
    ca = [{"factor_id": "FACTOR_egfr", "operator": ">=", "value": "30", "normalized_value": "30", "role": "inclusion"}]
    cb = [{"factor_id": "FACTOR_egfr", "operator": ">=", "value": "30.0", "normalized_value": "30.0", "role": "inclusion"}]

    same_rule = classify_disagreement(rec_a, ca, ga, None, rec_b, cb, gb, None)
    assert same_rule.disagreement_type == "No conflict"
    assert classify_disagreement(rec_a, ca, ga, None, rec_b, cb, gb, None, supersedes_edge=True).disagreement_type == "Temporal difference"


def test_certainty_scales_are_not_compared_as_if_they_were_equivalent():
    guidance = {"guideline_id": "G", "organization": "Org", "version": "1", "jurisdiction": "A", "care_setting": "General"}
    result = classify_disagreement(
        {"rec_id": "R1", "passage_id": "p1", "direction": "recommend"},
        [],
        guidance,
        {"certainty": "A"},
        {"rec_id": "R2", "passage_id": "p2", "direction": "recommend"},
        [],
        {**guidance, "guideline_id": "G2"},
        {"certainty": "1A"},
    )
    assert result.disagreement_type == "No conflict"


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


def test_probe_sensitivity_prefers_resolving_factor():
    # Age only flips between INDETERMINATE and APPLICABLE/INDETERMINATE; Diabetes resolves cleanly
    rec_a = {"rec_id": "R1", "action": "Start SGLT2i", "source_ref": "ADA p.2"}
    rec_b = {"rec_id": "R2", "action": "Stop SGLT2i", "source_ref": "NICE p.33"}
    conds_a = [
        {"factor_id": "FACTOR_diabetes_type", "operator": "==", "normalized_value": "T2D", "role": "inclusion"},
    ]
    conds_b = [
        {"factor_id": "FACTOR_diabetes_type", "operator": "==", "normalized_value": "none", "role": "inclusion"},
        {"factor_id": "FACTOR_age", "operator": ">=", "normalized_value": "18", "role": "inclusion"},
    ]
    profile = PatientProfile(known={}, unknown={"diabetes_type", "age"})
    dec = select_decisive_factor([(rec_a, conds_a), (rec_b, conds_b)], conds_a + conds_b, profile)
    assert dec.is_decisive is True
    assert dec.selected_factor == "diabetes_type"
    assert dec.decision_sensitivity_score > 0


def test_domain_aware_probes_respect_precision():
    k_probes = generate_factor_probes(
        "serum_potassium",
        [{"factor_id": "FACTOR_serum_potassium", "operator": ">", "normalized_value": "5.0"}],
    )
    assert k_probes == [4.9, 5.0, 5.1]


def test_factor_probes_and_outcomes_are_derived_from_kg_conditions():
    conditions_a = [{
        "factor_id": "FACTOR_new_biomarker",
        "attribute": "new biomarker",
        "operator": ">=",
        "normalized_value": "7.5",
        "role": "inclusion",
    }]
    conditions_b = [{
        "factor_id": "FACTOR_new_biomarker",
        "attribute": "new biomarker",
        "operator": "<",
        "normalized_value": "7.5",
        "role": "inclusion",
    }]
    assert generate_factor_probes("new_biomarker", conditions_a + conditions_b) == [7.4, 7.5, 7.6]

    session = ClarificationSessionState(
        query="Should this recommendation apply?",
        profile=PatientProfile(),
        competing_recs=[
            ({"rec_id": "R1"}, conditions_a),
            ({"rec_id": "R2"}, conditions_b),
        ],
        current_factor="new_biomarker",
    )
    outcomes = _derive_kg_post_clarification_outcomes(session, "new_biomarker")
    assert outcomes["new_biomarker=7.4"] == {"R1": "NOT_APPLICABLE", "R2": "APPLICABLE"}
    assert outcomes["new_biomarker=7.5"] == {"R1": "APPLICABLE", "R2": "NOT_APPLICABLE"}


def test_b5_query_adapter_accepts_only_query(monkeypatch):
    observed = {}

    def fake_run_b5_live(query, profile=None, top_k=8, use_llm=True, use_cache=True):
        observed.update(query=query, profile=profile, top_k=top_k, use_llm=use_llm, use_cache=use_cache)
        return {
            "answer": "grounded answer",
            "disagreement_type": None,
            "clarification_question": None,
            "citations": [],
            "competing_recs": [],
            "abstained": False,
            "uncertainty_preserved": False,
            "pipeline_diagnostics": {"route": "direct_answer"},
        }

    monkeypatch.setattr("src.engine.clarifier.run_b5_live", fake_run_b5_live)
    prediction = run_b5_live_query("query text only")
    assert observed == {"query": "query text only", "profile": None, "top_k": 8, "use_llm": True, "use_cache": True}
    assert prediction.case_id == ""
    assert prediction.pipeline_diagnostics == {"route": "direct_answer"}
    run_b5_live_query("query text only", use_cache=False)
    assert observed["use_cache"] is False


def test_factor_metrics_use_general_component_matching_and_do_not_score_kg_as_gold():
    cases = [{
        "case_id": "C1",
        "requires_clarification": True,
        "missing_factors": ["frailty_or_fall_risk"],
        "minimal_clarification_question": "Is the patient frail?",
        "expected_outcomes": {"Frailty": "Both recommendations avoid restriction."},
    }]
    prediction = SystemPrediction(
        case_id="C1",
        system_name="TEST",
        predicted_missing_factors=["frailty"],
        selected_factor="frailty",
        clarification_questions=["Is the patient frail?"],
        post_clarification_outcomes={"frailty=true": {"R1": "APPLICABLE"}},
        pipeline_diagnostics={
            "route": "conflict_pair",
            "conflict_selection": {"reason": "conflict_pair_selected"},
        },
    )

    metrics = evaluate_predictions([prediction], cases)
    assert metrics["missing_factors"]["f1"] == 1.0
    assert metrics["clarification"]["selected_factor_gold_match_rate"] == 1.0
    assert metrics["kg_diagnostics"]["question_factor_alignment_rate"] == 1.0
    outcome_eval = metrics["clarification"]["kg_outcome_evaluation"]
    assert outcome_eval["status"] == "not_scored"
    assert outcome_eval["independently_reviewed_structured_gold_coverage"] == 0.0
    assert metrics["pipeline_diagnostics"]["route_counts"] == {"conflict_pair": 1}
    assert metrics["pipeline_diagnostics"]["conflict_selection_reasons"] == {
        "conflict_pair_selected": 1
    }


def test_outcome_gold_coverage_requires_source_references_and_independent_review():
    case = {
        "case_id": "C1",
        "requires_clarification": True,
        "expected_outcomes": {"eGFR known": "Re-evaluate applicability."},
        "expected_outcomes_structured": [{
            "answers": {"egfr": 25},
            "recommendation_statuses": {"R1": "APPLICABLE"},
            "source_refs": ["Guideline p.1"],
            "independently_reviewed": True,
        }],
    }
    prediction = SystemPrediction(case_id="C1", system_name="TEST")

    metrics = evaluate_predictions([prediction], [case])
    assert metrics["clarification"]["kg_outcome_evaluation"][
        "independently_reviewed_structured_gold_coverage"
    ] == 1.0

    case["expected_outcomes_structured"][0]["independently_reviewed"] = False
    metrics = evaluate_predictions([prediction], [case])
    assert metrics["clarification"]["kg_outcome_evaluation"][
        "independently_reviewed_structured_gold_coverage"
    ] == 0.0


def test_conflict_pair_ranking_is_not_biased_by_unrelated_unknown_factors():
    primary = {
        "r": {"action": "Start SGLT2i"},
        "i": {"intervention_id": "SGLT2I", "canonical_name": "SGLT2 inhibitor"},
        "p": {"passage_id": "p1", "verbatim_text": "Start an SGLT2 inhibitor."},
    }
    competing = {
        "r2": {"action": "Avoid SGLT2i"},
        "i2": {"intervention_id": "SGLT2I", "canonical_name": "SGLT2 inhibitor"},
        "p2": {"passage_id": "p2", "verbatim_text": "Avoid an SGLT2 inhibitor."},
        "g2": {"guideline_id": "NICE_NG203"},
        "rel_type": "CONTRADICTS",
    }
    with_unrelated_conditions = {
        **primary,
        "conditions": [{"factor_id": "FACTOR_pregnancy", "operator": "==", "value": "true"}],
    }
    without_conditions = {**primary, "conditions": []}

    assert _score_conflict_relevance(
        "Should SGLT2i be started?",
        with_unrelated_conditions,
        competing,
        hit_sim_map={"p1": 0.9},
    ) == _score_conflict_relevance(
        "Should SGLT2i be started?",
        without_conditions,
        competing,
        hit_sim_map={"p1": 0.9},
    )


def test_continue_after_clarification_multi_turn():
    rec_a = {"rec_id": "R1", "action": "Start Finerenone", "source_ref": "ADA p.2"}
    conds_a = [
        {"factor_id": "FACTOR_egfr", "operator": ">=", "normalized_value": "25", "role": "inclusion"},
        {"factor_id": "FACTOR_serum_potassium", "operator": "<=", "normalized_value": "5.0", "role": "inclusion"},
    ]
    sess = ClarificationSessionState(
        query="Should this patient start finerenone?",
        profile=PatientProfile(),
        competing_recs=[(rec_a, conds_a)],
        disagreement_type="Single-recommendation applicability",
        current_factor="egfr",
    )
    out1 = continue_after_clarification(sess, "35", use_llm=False)
    assert out1["resolved"] is False
    assert out1["next_factor"] == "serum_potassium"
    assert out1["follow_up_question"] is not None

    sess2 = ClarificationSessionState(**out1["session_state"])
    out2 = continue_after_clarification(sess2, "4.4", use_llm=False)
    assert out2["resolved"] is True
    assert len(out2["applicable"]) == 1


def test_invalid_answer_keeps_same_factor_pending_without_marking_it_asked():
    conditions = [{
        "factor_id": "FACTOR_egfr",
        "operator": ">=",
        "normalized_value": "20",
        "role": "inclusion",
    }]
    session = ClarificationSessionState(
        query="Should treatment start?",
        profile=PatientProfile(),
        competing_recs=[({"rec_id": "R1", "action": "Start treatment"}, conditions)],
        current_factor="egfr",
        pending_question="What is the eGFR?",
    )

    output = continue_after_clarification(session, "not a number", use_llm=False)
    resumed = ClarificationSessionState(**output["session_state"])
    assert output["validation_error"]
    assert output["follow_up_question"] == "What is the eGFR?"
    assert resumed.current_factor == "egfr"
    assert "egfr" not in resumed.asked_factors
    assert "egfr" not in resumed.profile.known


def test_re_evaluate_preserves_genuine_uncertainty():
    rec_a = {"rec_id": "R1", "action": "0.8 g/kg", "source_ref": "KDIGO p.42"}
    rec_b = {"rec_id": "R2", "action": "No low protein", "source_ref": "NICE p.24"}
    out = re_evaluate_after_answer([(rec_a, []), (rec_b, [])], PatientProfile(), "frailty", "false", conflict_type="Genuine disagreement")
    assert out["uncertainty_preserved"] is True


def test_eval_metrics_and_runner(tmp_path: Path):
    cases = [
        {"case_id": "C1", "query": "q1", "disagreement_type": "Applicability difference", "missing_factors": ["eGFR"], "requires_clarification": True, "expected_outcomes": {"eGFR known": "Re-evaluate applicability."}, "guideline_a": {"id": "ADA_2025", "page": 2}, "guideline_b": {"id": "NICE_NG203", "page": 33}},
        {"case_id": "C2", "query": "q2", "disagreement_type": "Genuine disagreement", "missing_factors": [], "requires_clarification": False, "guideline_a": {"id": "KDIGO_2024", "page": 42}, "guideline_b": {"id": "NICE_NG203", "page": 24}},
        {"case_id": "C3", "query": "q3", "disagreement_type": "ABSTAIN", "missing_factors": [], "requires_clarification": False},
    ]

    def dummy_sys(query: str) -> SystemPrediction:
        if query == "q1":
            return SystemPrediction(
                system_name="TEST",
                predicted_disagreement_type="Applicability difference",
                predicted_missing_factors=["eGFR"],
                clarification_questions=["What is eGFR?"],
                citations=[CitationRef(guideline_id="ADA_2025", page_number=2)],
            )
        if query == "q2":
            return SystemPrediction(
                system_name="TEST",
                predicted_disagreement_type="Genuine disagreement",
                citations=[CitationRef(guideline_id="KDIGO_2024", page_number=42)],
                uncertainty_preserved=True,
            )
        return SystemPrediction(system_name="TEST", predicted_disagreement_type="ABSTAIN", abstained=True)

    summary = run_evaluation("TEST", dummy_sys, cases=cases, out_dir=tmp_path)
    assert summary["conflict_classification"]["accuracy"] == 1.0
    assert summary["missing_factors"]["f1"] == 1.0
    assert summary["grounding_and_safety"]["appropriate_abstention_rate"] == 1.0
    assert summary["grounding_and_safety"]["abstention_cases"] == 1
    assert summary["grounding_and_safety"]["appropriate_abstentions"] == 1
    assert summary["grounding_and_safety"]["false_resolution_rate"] == 0.0
    assert summary["grounding_and_safety"]["genuine_disagreement_cases"] == 1
    assert summary["grounding_and_safety"]["false_resolutions"] == 0
    assert summary["clarification"]["kg_outcome_evaluation"]["status"] == "not_scored"
    assert (tmp_path / "TEST_rubric.csv").exists()
    rubric = (tmp_path / "TEST_rubric.csv").read_text(encoding="utf-8")
    assert "gold_expected_outcomes" in rubric
    assert "Re-evaluate applicability." in rubric


def test_provenance_edge_cases_step2():
    from src.kg.provenance import _phrase_pattern, condition_source_support_failure

    # 1. Empty stopword-only phrase returns None (never empty \b\b)
    assert _phrase_pattern("the status of") is None

    # 2. K+ stays intact and matches serum K+
    k_pat = _phrase_pattern("K+")
    assert k_pat is not None and "k\\+" in k_pat
    assert (
        condition_source_support_failure(
            {
                "factor_id": "FACTOR_serum_potassium",
                "attribute": "K+",
                "operator": ">=",
                "value": "5.5",
                "passage_id": "p1",
                "source_ref": "G p.1",
                "condition_source_text": "Stop therapy if K+ >= 5.5 mmol/L.",
            }
        )
        is None
    )

    # 3. Numeric float equivalence ("30.0" vs "30") and comma stripping ("1,000")
    assert (
        condition_source_support_failure(
            {
                "factor_id": "FACTOR_uacr",
                "attribute": "uACR",
                "operator": ">=",
                "value": "30.0",
                "passage_id": "p2",
                "source_ref": "G p.2",
                "condition_source_text": "Recommend if uACR >= 30 mg/g and < 1,000 mg/g.",
            }
        )
        is None
    )
    assert (
        condition_source_support_failure(
            {
                "factor_id": "FACTOR_uacr",
                "attribute": "uACR",
                "operator": "<=",
                "value": "1000",
                "passage_id": "p2b",
                "source_ref": "G p.2",
                "condition_source_text": "Upper urinary albumin threshold is 1,000 mg/g.",
            }
        )
        is None
    )

    # 4. Dual-polarity phrasing ("with or without diabetes") is not falsely negated
    assert (
        condition_source_support_failure(
            {
                "factor_id": "FACTOR_diabetes_type",
                "attribute": "diabetes",
                "value": "true",
                "value_type": "boolean",
                "passage_id": "p3",
                "source_ref": "G p.3",
                "condition_source_text": "Beneficial in patients with or without diabetes.",
            }
        )
        is None
    )

    # 5. Hyphenated range "30-60" extracts positive bounds (30 and 60, not -60)
    assert (
        condition_source_support_failure(
            {
                "factor_id": "FACTOR_egfr",
                "attribute": "eGFR",
                "operator": "between",
                "value": "30-60",
                "passage_id": "p4",
                "source_ref": "G p.4",
                "condition_source_text": "Use in patients with eGFR 30-60 mL/min/1.73m2.",
            }
        )
        is None
    )

    # 6. Boolean "0" / "1" checks polarity when value_type == "boolean"
    assert (
        condition_source_support_failure(
            {
                "factor_id": "FACTOR_hypertension",
                "attribute": "hypertension",
                "value": "0",
                "value_type": "boolean",
                "passage_id": "p5",
                "source_ref": "G p.5",
                "condition_source_text": "Adults without hypertension.",
            }
        )
        is None
    )
    assert (
        condition_source_support_failure(
            {
                "factor_id": "FACTOR_hypertension",
                "attribute": "hypertension",
                "value": "0",
                "value_type": "boolean",
                "passage_id": "p6",
                "source_ref": "G p.6",
                "condition_source_text": "Adults with hypertension.",
            }
        )
        == "boolean_polarity_not_supported"
    )


def test_llm_router_sqlite_cache_and_structured_call(tmp_path: Path, monkeypatch):
    from types import SimpleNamespace
    from pydantic import BaseModel
    from src.engine import llm_router

    monkeypatch.setattr(llm_router, "CACHE_DB_PATH", tmp_path / "cache.db")
    llm_router.cache_set("retrieval", "k1", {"hits": [1, 2]}, model="test")
    assert llm_router.cache_get("retrieval", "k1") == {"hits": [1, 2]}
    assert llm_router.cache_get("other_ns", "k1") is None

    monkeypatch.delenv("LLM_MODEL", raising=False)
    monkeypatch.setenv("OLLAMA_API_BASE", "http://localhost:11434")
    assert llm_router.detect_llm_model() == "ollama_chat/qwen2.5:7b"

    class OutModel(BaseModel):
        answer: str
        score: int

    calls = {"n": 0}

    def fake_completion(**kwargs):
        calls["n"] += 1
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content='{"answer": "ok", "score": 5}'))]
        )

    import litellm

    monkeypatch.setattr(litellm, "completion", fake_completion)
    res1 = llm_router.cached_structured_llm_call("test prompt", OutModel, model="ollama_chat/qwen2.5:7b")
    res2 = llm_router.cached_structured_llm_call("test prompt", OutModel, model="ollama_chat/qwen2.5:7b")
    assert res1 is not None and res1.answer == "ok" and res1.score == 5
    assert res2 is not None and res2.score == 5
    assert calls["n"] == 1


def test_step7_context_difference_strength_level_and_dedup():
    ga = {"guideline_id": "KDIGO_2024", "organization": "KDIGO", "version": "2024", "jurisdiction": "International", "care_setting": "General"}
    gb = {"guideline_id": "NICE_NG203", "organization": "NICE", "version": "NG203", "jurisdiction": "UK", "care_setting": "Primary"}
    ctx_b = [{
        "factor_id": "FACTOR_dipstick_type",
        "attribute": "dipstick_type",
        "operator": "==",
        "value": "ACR-specific",
        "normalized_value": "ACR-specific",
        "role": "context",
        "passage_id": "p2",
        "source_ref": "NICE p.9",
        "condition_source_text": "Use ACR-specific reagent strips.",
    }]
    res_ctx = classify_disagreement(
        {"rec_id": "R1", "passage_id": "p1", "direction": "recommend", "strength_level": "strong"},
        [],
        ga,
        None,
        {"rec_id": "R2", "passage_id": "p2", "direction": "recommend", "strength_level": "strong"},
        ctx_b,
        gb,
        None,
    )
    assert res_ctx.disagreement_type == "Context difference"

    # Same jurisdiction + strength_level mismatch -> Evidence difference
    res_ev = classify_disagreement(
        {"rec_id": "R1", "passage_id": "p1", "direction": "recommend", "strength_level": "strong"},
        [],
        ga,
        {"certainty": "Ungraded"},
        {"rec_id": "R2", "passage_id": "p2", "direction": "recommend", "strength_level": "conditional"},
        [],
        {**ga, "guideline_id": "KDIGO_2"},
        {"certainty": "Ungraded"},
    )
    assert res_ev.disagreement_type == "Evidence difference"

    # verbalize_question deduplicates affected_actions in LLM prompt cleanly
    captured = {}

    def fake_verbalize_call(prompt, **kwargs):
        captured["prompt"] = prompt
        return "What is the patient's eGFR?"

    from src.engine import clarifier

    orig = clarifier.cached_llm_call
    clarifier.cached_llm_call = fake_verbalize_call
    try:
        verbalize_question("egfr", ">= 20", "Start SGLT2i?", affected_actions=["SGLT2 inhibitor", "SGLT2 inhibitor"], use_llm=True)
    finally:
        clarifier.cached_llm_call = orig
    assert "SGLT2 inhibitor / SGLT2 inhibitor" not in captured["prompt"]
    assert "Affected recommendations: SGLT2 inhibitor" in captured["prompt"]


def test_b5_live_no_clarification_on_context_or_evidence_difference(monkeypatch):
    from src.engine import clarifier

    # 1. Context difference: differing jurisdictions + dipstick_type context condition
    ctx_primary = {
        "r": {"rec_id": "R_CTX1", "action": "Spot uACR", "direction": "recommend", "strength_level": "strong"},
        "g": {"guideline_id": "ADA_2025", "organization": "ADA", "version": "2025", "jurisdiction": "US", "care_setting": "General"},
        "p": {"passage_id": "p1", "page_number": 3, "section": "11.1", "source_ref": "ADA p.3", "verbatim_text": "Collect spot urine uACR."},
        "conditions": [],
    }
    ctx_competing = {
        "source_rec_id": "R_CTX1",
        "rel_type": "CONTRADICTS",
        "r2": {"rec_id": "R_CTX2", "action": "ACR reagent strips", "direction": "recommend", "strength_level": "strong"},
        "g2": {"guideline_id": "NICE_NG203", "organization": "NICE", "version": "NG203", "jurisdiction": "UK", "care_setting": "Primary"},
        "p2": {"passage_id": "p2", "page_number": 9, "section": "1.1.11", "source_ref": "NICE p.9", "verbatim_text": "Use ACR-specific reagent strips."},
        "conditions": [{
            "factor_id": "FACTOR_dipstick_type",
            "attribute": "dipstick_type",
            "operator": "==",
            "value": "ACR-specific",
            "normalized_value": "ACR-specific",
            "role": "context",
            "passage_id": "p2",
            "source_ref": "NICE p.9",
            "condition_source_text": "Use ACR-specific reagent strips.",
        }],
    }
    monkeypatch.setattr(
        clarifier,
        "retrieve_hybrid_context",
        lambda q, top_k=8, use_cache=True: {
            "abstain": False,
            "best_similarity": 0.9,
            "target_guidelines": [],
            "hits": [{"guideline_id": "ADA_2025", "page_number": 3, "section": "11.1", "passage_id": "p1", "source_ref": "ADA p.3", "text": "Collect spot urine uACR.", "similarity": 0.9}],
            "subgraph": {"recommendations": [ctx_primary], "conflicts": [ctx_competing]},
        },
    )
    out_ctx = clarifier.run_b5_live("Should dipstick testing be used for albuminuria?", use_llm=False)
    assert out_ctx["disagreement_type"] == "Context difference"
    assert out_ctx["clarification_question"] is None
    assert out_ctx["is_decisive"] is False

    # 2. Evidence difference: shared numeric context target (SBP < 120 vs < 140)
    ev_primary = {
        "r": {"rec_id": "R_EV1", "action": "Blood pressure management", "direction": "conditional", "strength_level": "conditional"},
        "g": {"guideline_id": "KDIGO_2024", "organization": "KDIGO", "version": "2024", "jurisdiction": "International", "care_setting": "General"},
        "p": {"passage_id": "p3", "page_number": 43, "section": "3.4.1", "source_ref": "KDIGO p.43", "verbatim_text": "Target SBP <120 mmHg."},
        "e": {"certainty": "Moderate"},
        "conditions": [{
            "factor_id": "FACTOR_sbp", "attribute": "SBP", "operator": "<", "value": "120", "normalized_value": "120",
            "role": "context", "passage_id": "p3", "source_ref": "KDIGO p.43", "condition_source_text": "Target SBP <120 mmHg.",
        }],
    }
    ev_competing = {
        "source_rec_id": "R_EV1",
        "rel_type": "CONTRADICTS",
        "r2": {"rec_id": "R_EV2", "action": "Blood pressure management", "direction": "recommend", "strength_level": "strong"},
        "g2": {"guideline_id": "NICE_NG203", "organization": "NICE", "version": "NG203", "jurisdiction": "UK", "care_setting": "General"},
        "p2": {"passage_id": "p4", "page_number": 30, "section": "1.6.1", "source_ref": "NICE p.30", "verbatim_text": "Target SBP <140 mmHg."},
        "e2": {"certainty": "Ungraded"},
        "conditions": [{
            "factor_id": "FACTOR_sbp", "attribute": "SBP", "operator": "<", "value": "140", "normalized_value": "140",
            "role": "context", "passage_id": "p4", "source_ref": "NICE p.30", "condition_source_text": "Target SBP <140 mmHg.",
        }],
    }
    monkeypatch.setattr(
        clarifier,
        "retrieve_hybrid_context",
        lambda q, top_k=8, use_cache=True: {
            "abstain": False,
            "best_similarity": 0.9,
            "target_guidelines": [],
            "hits": [{"guideline_id": "KDIGO_2024", "page_number": 43, "section": "3.4.1", "passage_id": "p3", "source_ref": "KDIGO p.43", "text": "Target SBP <120 mmHg.", "similarity": 0.9}],
            "subgraph": {"recommendations": [ev_primary], "conflicts": [ev_competing]},
        },
    )
    out_ev = clarifier.run_b5_live("What systolic blood pressure target applies?", use_llm=False)
    assert out_ev["disagreement_type"] == "Evidence difference"
    assert out_ev["clarification_question"] is None
    assert out_ev["is_decisive"] is False


def test_ollama_calls_pass_num_ctx_and_keep_alive(tmp_path: Path, monkeypatch):
    from types import SimpleNamespace
    from pydantic import BaseModel
    import litellm
    from src.engine import llm_router

    monkeypatch.setattr(llm_router, "CACHE_DB_PATH", tmp_path / "cache.db")
    seen_kwargs: list[dict] = []

    def fake_completion(**kwargs):
        seen_kwargs.append(kwargs)
        content = '{"ok": true}' if "response_format" in kwargs else "hello"
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content))])

    class Ack(BaseModel):
        ok: bool

    monkeypatch.setattr(litellm, "completion", fake_completion)
    assert llm_router.cached_llm_call("hi", model="ollama_chat/qwen2.5:7b", use_cache=False) == "hello"
    ack = llm_router.cached_structured_llm_call("hi", Ack, model="ollama_chat/qwen2.5:7b", use_cache=False)
    assert ack is not None and ack.ok is True
    assert len(seen_kwargs) == 2
    for kw in seen_kwargs:
        assert kw["extra_body"]["options"]["num_ctx"] == 2048
        assert kw["extra_body"]["keep_alive"] == "30m"
