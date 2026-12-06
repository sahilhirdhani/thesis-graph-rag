from __future__ import annotations

from src.ingest.extract_and_load import extract_and_build_layer2
from src.ingest.knowledge_extractor import (
    extract_conditions_from_text,
    extract_recommendation_from_passage,
    validate_dependencies,
    validate_provenance,
)
from src.kg.schema import (
    ClassifiedSentence,
    ConditionNode,
    RecommendationNode,
    SentenceDependency,
    SentenceType,
    SourcePassageNode,
)


def _sample_passage(pid: str, text: str, ptype: str = "RECOMMENDATION", rec_id: str = "11.5a") -> SourcePassageNode:
    return SourcePassageNode(
        passage_id=pid,
        guideline_id="ADA_2025",
        verbatim_text=text,
        section=rec_id,
        page_number=2,
        source_ref=f"ADA 2025, p.2 ({rec_id})",
        recommendation_id=rec_id,
        passage_type=ptype,  # type: ignore[arg-type]
        sentence_ids=[f"{pid}_s1"],
    )


def test_condition_extraction_attributes_operators_units_roles():
    text = (
        "11.5c We recommend finerenone for adults with T2D if eGFR >=25 mL/min/1.73m2 "
        "and uACR >=30 mg/g, unless potassium >5.0 mmol/L."
    )
    conds, groups, factors = extract_conditions_from_text(
        text=text,
        rec_id="ADA_2025_11.5c",
        passage_id="p1",
        sentence_ids=["p1_s1"],
        page_number=2,
        source_ref="ADA 2025, p.2",
    )
    attrs = {c.attribute: c for c in conds}
    assert attrs["eGFR"].operator == ">=" and attrs["eGFR"].value == "25" and attrs["eGFR"].unit == "mL/min/1.73m2"
    assert attrs["uACR"].operator == ">=" and attrs["uACR"].value == "30"
    assert attrs["serum_potassium"].role == "exclusion"
    assert "FACTOR_egfr" in factors


def test_recommendation_extraction_populates_fields_and_intervention():
    p = _sample_passage(
        "p_sglt2",
        "11.5a For people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended if eGFR >=20. A",
    )
    rec, interv, ev = extract_recommendation_from_passage(p)
    assert rec is not None
    assert rec.direction == "recommend"
    assert rec.action_type == "drug"
    assert interv is not None and interv.intervention_id == "INT_SGLT2I"
    assert ev is not None and ev.certainty == "High"


def test_dependency_validation_rejects_semantically_invalid_links():
    s_rec = ClassifiedSentence(
        sentence_id="s1",
        text="Offer an ACE inhibitor.",
        sentence_type=SentenceType.RECOMMENDATION,
        guideline_id="NICE_NG203",
        page_number=32,
        recommendation_id="1.6.4",
    )
    s_bad_mon = ClassifiedSentence(
        sentence_id="s2",
        text="This is general historical background.",
        sentence_type=SentenceType.MONITORING,
        guideline_id="NICE_NG203",
        page_number=32,
        recommendation_id="1.6.4",
    )
    dep = SentenceDependency(
        source_sentence_id="s2",
        target_sentence_id="s1",
        relation_type="MONITORING_FOR",
        confidence=0.9,
    )
    valid, rejected = validate_dependencies([dep], {"s1": s_rec, "s2": s_bad_mon})
    assert len(valid) == 0
    assert len(rejected) == 1 and rejected[0]["reason"] == "no_monitoring_semantics"


def test_provenance_validation_rejects_ungrounded_condition():
    p = _sample_passage("p_prov", "11.5a We recommend SGLT2i if eGFR >=20.")
    bad_cond = ConditionNode(
        cond_id="bad1",
        rec_id="r1",
        role="inclusion",
        attribute="eGFR",
        operator=">=",
        value="999",  # hallucinated threshold not in passage
        passage_id="p_prov",
        page_number=2,
        source_ref="ADA 2025, p.2",
    )
    rec = RecommendationNode(
        rec_id="r1",
        guideline_id="ADA_2025",
        action="SGLT2i",
        action_type="drug",
        direction="recommend",
        strength="Strong",
        target_population="Adults with CKD",
        passage_id="p_prov",
        page_number=2,
        source_ref="ADA 2025, p.2",
    )
    ok, valid_conds, rejected = validate_provenance(rec, [bad_cond], p)
    assert ok is True
    assert len(valid_conds) == 0
    assert len(rejected) == 1 and rejected[0]["reason"] == "numeric_value_not_found_in_source"


def test_logical_condition_grouping_preserves_and_or_not():
    text = "Offer SGLT2i if eGFR 45-90 and uACR >=22.6 mg/mmol or type 2 diabetes, excluding polycystic kidney disease."
    conds, groups, _ = extract_conditions_from_text(
        text=text,
        rec_id="NICE_1.6.9",
        passage_id="p_nice",
        sentence_ids=["s1"],
        page_number=33,
        source_ref="NICE NG203, p.33",
    )
    ops = {g.logic_op for g in groups}
    assert {"AND", "OR", "NOT"}.issubset(ops)
    assert any(c.logic_group == "OR" for c in conds)
    assert any(c.role == "exclusion" for c in conds)


def test_uncertainty_handling_flags_incomplete_conditional_extraction():
    p = _sample_passage(
        "p_unc",
        "We suggest individualized treatment where appropriate.",
        ptype="RECOMMENDATION",
        rec_id="",
    )
    p.recommendation_id = None
    p.metadata = {"has_uncertainty": True}
    bundle = extract_and_build_layer2([p], [], [], use_llm=False)
    assert len(bundle.recommendations) == 1
    assert bundle.recommendations[0].uncertain is True
    assert bundle.recommendations[0].confidence < 0.72
