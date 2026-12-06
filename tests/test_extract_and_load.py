from __future__ import annotations

from src.ingest.extract_and_load import (
    extract_and_build_layer2,
    filter_actionable_passages,
    normalize_condition,
)
from src.kg.schema import ConditionNode, EdgeType, SourcePassageNode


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
