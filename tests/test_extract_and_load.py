from __future__ import annotations

from src.ingest import extract_and_load as extract_mod
from src.ingest.extract_and_load import (
    ExtractedConditionItem,
    ExtractedPassagePayload,
    _condense_passage_for_extraction,
    extract_and_build_layer2,
    filter_actionable_passages,
    normalize_condition,
)
from src.kg.schema import (
    ClassifiedSentence,
    ConditionNode,
    EdgeType,
    SentenceType,
    SourcePassageNode,
)


def test_filter_actionable_excludes_children_and_background():
    passages = [
        SourcePassageNode(
            passage_id="p1",
            guideline_id="ADA_2025",
            verbatim_text="11.5a SGLT2i is recommended if eGFR >=20.",
            section="11.5a",
            page_number=2,
            source_ref="ADA 2025, p.2",
            passage_type="RECOMMENDATION",
        ),
        SourcePassageNode(
            passage_id="p1_c1",
            guideline_id="ADA_2025",
            verbatim_text="Child chunk",
            section="11.5a",
            page_number=2,
            source_ref="ADA 2025, p.2",
            parent_passage_id="p1",
            passage_type="RECOMMENDATION",
        ),
        SourcePassageNode(
            passage_id="p_bg",
            guideline_id="ADA_2025",
            verbatim_text="Conflicts of interest disclosures.",
            section="FrontMatter",
            page_number=1,
            source_ref="ADA 2025, p.1",
            passage_type="GENERAL",
        ),
    ]
    kept = filter_actionable_passages(passages)
    assert [p.passage_id for p in kept] == ["p1"]


def test_unit_and_factor_normalization():
    c = ConditionNode(
        cond_id="c1",
        rec_id="r1",
        role="inclusion",
        attribute="ACR",
        operator=">=",
        value="200",
        unit="mg/g",
        passage_id="p1",
        page_number=2,
        source_ref="ADA 2024, p.2",
    )
    nc = normalize_condition(c)
    assert nc.attribute == "uACR"
    assert nc.factor_id == "FACTOR_uacr"
    assert nc.normalized_unit == "mg/mmol"
    assert nc.normalized_value == "22.6"


def test_cross_guideline_edges_supersedes_contradicts_differs_clarify():
    p_ada24 = SourcePassageNode(
        passage_id="p_24",
        guideline_id="ADA_2024",
        verbatim_text="11.5b For people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended if eGFR >=20 and uACR >=200 mg/g. B",
        section="11.5b",
        page_number=2,
        source_ref="ADA 2024, p.2 (11.5b)",
        recommendation_id="11.5b",
        passage_type="RECOMMENDATION",
    )
    p_ada25 = SourcePassageNode(
        passage_id="p_25",
        guideline_id="ADA_2025",
        verbatim_text="11.5a For people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended if eGFR >=20. A",
        section="11.5a",
        page_number=2,
        source_ref="ADA 2025, p.2 (11.5a)",
        recommendation_id="11.5a",
        passage_type="RECOMMENDATION",
    )
    p_ukka = SourcePassageNode(
        passage_id="p_uk",
        guideline_id="UKKA_2023",
        verbatim_text="We suggest initiating dapagliflozin (SGLT2 inhibitor) in people with eGFR <20 mL/min/1.73m2. 2B",
        section="Rec 3",
        page_number=3,
        source_ref="UKKA 2023, p.3",
        recommendation_id="Rec 3",
        passage_type="RECOMMENDATION",
    )

    bundle = extract_and_build_layer2([p_ada24, p_ada25, p_ukka], [], [], use_llm=False)
    etypes = {e.edge_type for e in bundle.semantic_edges}
    assert EdgeType.SUPERSEDES in etypes
    assert EdgeType.CONTRADICTS in etypes
    assert EdgeType.DIFFERS_DUE_TO in etypes
    assert EdgeType.REQUIRES_CLARIFICATION in etypes
    assert EdgeType.IS_CLASS_OF in etypes
    assert EdgeType.APPLIES_TO in etypes


def test_condense_passage_strips_rationale_and_falls_back():
    p = SourcePassageNode(
        passage_id="p_cond",
        guideline_id="KDIGO_2024",
        verbatim_text="Recommend SGLT2i. Start if eGFR >=20. Long trial rationale history.",
        section="3.7.1",
        page_number=42,
        source_ref="KDIGO 2024, p.42",
        sentence_ids=["s1", "s2", "s3"],
        passage_type="RECOMMENDATION",
    )
    sents = {
        "s1": ClassifiedSentence(
            sentence_id="s1",
            text="Recommend SGLT2i.",
            sentence_type=SentenceType.RECOMMENDATION,
            guideline_id="KDIGO_2024",
            page_number=42,
        ),
        "s2": ClassifiedSentence(
            sentence_id="s2",
            text="Long trial rationale history.",
            sentence_type=SentenceType.RATIONALE,
            guideline_id="KDIGO_2024",
            page_number=42,
        ),
        "s3": ClassifiedSentence(
            sentence_id="s3",
            text="Start if eGFR >=20.",
            sentence_type=SentenceType.CONDITION,
            guideline_id="KDIGO_2024",
            page_number=42,
        ),
    }
    condensed = _condense_passage_for_extraction(p, sents)
    assert "Recommend SGLT2i." in condensed
    assert "Start if eGFR >=20." in condensed
    assert "Long trial rationale history." not in condensed

    p_no_sents = SourcePassageNode(
        passage_id="p_empty",
        guideline_id="KDIGO_2024",
        verbatim_text="Fallback raw passage text.",
        section="3.7.2",
        page_number=43,
        source_ref="KDIGO 2024, p.43",
        passage_type="RECOMMENDATION",
    )
    assert _condense_passage_for_extraction(p_no_sents, {}) == "Fallback raw passage text."


def test_extract_and_build_layer2_condensed_prompt_and_deterministic_fallback(monkeypatch):
    seen_prompts: list[str] = []

    def fake_structured_llm(prompt: str, response_model, system_tag: str = "", model=None, max_tokens: int = 450, **kwargs):
        seen_prompts.append(prompt)
        return ExtractedPassagePayload(
            action="Initiate SGLT2 inhibitor",
            direction="recommend",
            target_population="adults with CKD",
            conditions=[
                ExtractedConditionItem(
                    role="inclusion",
                    attribute="eGFR",
                    operator=">=",
                    value="ungrounded prose threshold",
                    unit="mL/min/1.73m2",
                    logic_group="AND",
                )
            ],
        )

    monkeypatch.setattr(extract_mod, "detect_llm_model", lambda: "ollama_chat/qwen2.5:7b")
    monkeypatch.setattr(extract_mod, "cached_structured_llm_call", fake_structured_llm)

    p = SourcePassageNode(
        passage_id="p_llm_1",
        guideline_id="KDIGO_2024",
        verbatim_text="We recommend initiating an SGLT2i in adults with CKD if eGFR >=20 mL/min/1.73m2. Historical meta-analysis discussion only.",
        section="3.7.1",
        page_number=42,
        source_ref="KDIGO 2024, p.42",
        recommendation_id="3.7.1",
        sentence_ids=["sl1", "sl2", "sl3"],
        passage_type="RECOMMENDATION",
    )
    sentences = [
        ClassifiedSentence(
            sentence_id="sl1",
            text="We recommend initiating an SGLT2i in adults with CKD",
            sentence_type=SentenceType.RECOMMENDATION,
            guideline_id="KDIGO_2024",
            page_number=42,
        ),
        ClassifiedSentence(
            sentence_id="sl2",
            text="if eGFR >=20 mL/min/1.73m2.",
            sentence_type=SentenceType.CONDITION,
            guideline_id="KDIGO_2024",
            page_number=42,
        ),
        ClassifiedSentence(
            sentence_id="sl3",
            text="Historical meta-analysis discussion only.",
            sentence_type=SentenceType.RATIONALE,
            guideline_id="KDIGO_2024",
            page_number=42,
        ),
    ]

    bundle = extract_and_build_layer2([p], sentences, [], use_llm=True)
    assert len(seen_prompts) == 1
    assert "if eGFR >=20" in seen_prompts[0]
    assert "Historical meta-analysis discussion only." not in seen_prompts[0]
    # All LLM conditions failed provenance -> deterministic fallback recovered grounded eGFR >= 20
    assert any(c.factor_id == "FACTOR_egfr" and c.value == "20" for c in bundle.conditions)
