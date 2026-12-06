from __future__ import annotations

from src.ingest.recommendation_chunker import (
    detect_recommendation_boundaries,
    generate_recommendation_passages,
    map_context_dependencies,
)
from src.ingest.section_hierarchy import assign_section_hierarchy
from src.ingest.sentence_classifier import classify_blocks_to_sentences
from src.ingest.structure_extractor import clean_pdf_text
from src.kg.schema import DocumentBlock, SentenceType


def _make_block(
    bid: str,
    page: int,
    order: int,
    btype: str,
    text: str,
    font_size: float = 10.0,
    is_bold: bool = False,
    rec_id: str | None = None,
    uncertain: bool = False,
) -> DocumentBlock:
    return DocumentBlock(
        block_id=bid,
        guideline_id="KDIGO_2024",
        page_number=page,
        block_order=order,
        block_type=btype,  # type: ignore[arg-type]
        text=text,
        font_size=font_size,
        is_bold=is_bold,
        heading_uncertain=uncertain,
        recommendation_id=rec_id,
    )


def test_multiple_recommendations_same_page():
    blocks = [
        _make_block("b1", 1, 1, "heading", "3.7 SGLT2 inhibitors", font_size=13.0, is_bold=True),
        _make_block("b2", 1, 2, "paragraph", "Recommendation 3.7.1: We recommend SGLT2i for T2D and eGFR >=20.", rec_id="Recommendation 3.7.1"),
        _make_block("b3", 1, 3, "paragraph", "Recommendation 3.7.2: We suggest SGLT2i for adults without diabetes if ACR >=200.", rec_id="Recommendation 3.7.2"),
    ]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    passages = generate_recommendation_passages(sents, deps)

    rec_ids = [p.recommendation_id for p in passages]
    assert "Recommendation 3.7.1" in rec_ids
    assert "Recommendation 3.7.2" in rec_ids
    assert len(passages) == 2


def test_recommendation_spanning_multiple_pages():
    blocks = [
        _make_block("b1", 43, 1, "heading", "3.4 Blood pressure control", font_size=13.0, is_bold=True),
        _make_block("b2", 43, 2, "paragraph", "Recommendation 3.4.1: We suggest targeting SBP <120 mmHg when tolerated.", rec_id="Recommendation 3.4.1"),
        _make_block("b3", 44, 1, "paragraph", "This recommendation applies when standardized office BP is used."),
    ]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    passages = generate_recommendation_passages(sents, deps)

    assert len(passages) == 1
    assert passages[0].metadata["pages_spanned"] == [43, 44]
    assert "standardized office BP" in passages[0].verbatim_text


def test_conditions_in_separate_paragraphs():
    blocks = [
        _make_block("b1", 2, 1, "paragraph", "11.5c We recommend a nonsteroidal MRA.", rec_id="11.5c"),
        _make_block("b2", 2, 2, "paragraph", "These individuals must have eGFR >=25 mL/min/1.73m2 and normal potassium."),
    ]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    passages = generate_recommendation_passages(sents, deps)

    assert len(passages) == 1
    assert "eGFR >=25" in passages[0].verbatim_text
    assert any(d["relation_type"] == "QUALIFIES" for d in passages[0].dependencies)


def test_monitoring_associated_with_recommendation():
    blocks = [
        _make_block("b1", 2, 1, "paragraph", "11.4a Offer an ACE inhibitor or ARB.", rec_id="11.4a"),
        _make_block("b2", 2, 2, "paragraph", "Monitor serum creatinine and potassium within 7-14 days after initiation."),
    ]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    passages = generate_recommendation_passages(sents, deps)

    assert len(passages) == 1
    assert any(d["relation_type"] == "MONITORING_FOR" for d in passages[0].dependencies)


def test_exceptions_and_contraindications():
    blocks = [
        _make_block("b1", 4, 1, "paragraph", "Recommendation 1.6.1: Offer RAS blockade.", rec_id="Recommendation 1.6.1"),
        _make_block("b2", 4, 2, "paragraph", "Do not offer a combination of RAS antagonists. Temporarily withhold during acute illness."),
    ]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    types = {s.sentence_type for s in sents}
    assert SentenceType.CONTRAINDICATION in types
    assert SentenceType.EXCEPTION in types


def test_nested_section_headings():
    blocks = [
        _make_block("b1", 1, 1, "heading", "Chapter 3: Delaying CKD progression", font_size=15.0, is_bold=True),
        _make_block("b2", 1, 2, "heading", "3.7 SGLT2 inhibitors", font_size=13.0, is_bold=True),
        _make_block("b3", 1, 3, "paragraph", "Recommendation 3.7.1: We recommend SGLT2i.", rec_id="Recommendation 3.7.1"),
    ]
    assign_section_hierarchy(blocks)
    assert blocks[2].section_path == [
        "Chapter 3: Delaying CKD progression",
        "3.7 SGLT2 inhibitors",
    ]


def test_unrecognized_heading_retains_uncertainty():
    blocks = [
        _make_block("b1", 5, 1, "heading", "Special Clinical Note", font_size=11.0, is_bold=True, uncertain=True),
        _make_block("b2", 5, 2, "paragraph", "Consider individualised care."),
    ]
    assign_section_hierarchy(blocks)
    assert blocks[0].heading_uncertain is True


def test_long_recommendation_exceeding_token_limit():
    long_sents = " ".join(
        [f"Sentence {i}: We recommend SGLT2i when eGFR >=20 and condition {i} holds." for i in range(1, 25)]
    )
    blocks = [_make_block("b1", 10, 1, "paragraph", f"Recommendation 3.7.1: {long_sents}", rec_id="Recommendation 3.7.1")]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    passages = generate_recommendation_passages(sents, deps, max_tokens=80)

    parents = [p for p in passages if p.parent_passage_id is None]
    children = [p for p in passages if p.parent_passage_id is not None]
    assert len(parents) == 1
    assert parents[0].metadata["is_parent"] is True
    assert len(children) >= 2
    assert all(c.parent_passage_id == parents[0].passage_id for c in children)
    assert all(c.recommendation_id == "Recommendation 3.7.1" for c in children)


def test_recommendation_with_no_explicit_conditions():
    blocks = [_make_block("b1", 42, 1, "paragraph", "Recommendation 3.2.2.1: We recommend 150 minutes of physical activity weekly.", rec_id="Recommendation 3.2.2.1")]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    passages = generate_recommendation_passages(sents, deps)

    assert len(passages) == 1
    assert passages[0].passage_type == "RECOMMENDATION"
    assert passages[0].dependencies == []


def test_ambiguous_sentence_dependency_records_uncertainty():
    blocks = [
        _make_block("b1", 1, 1, "paragraph", "Recommendation 1.1: Offer therapy A.", rec_id="Recommendation 1.1"),
        _make_block("b2", 1, 2, "paragraph", "Background data vary across regions."),
    ]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    assert len(deps) == 1
    assert deps[0].uncertain is True


def test_table_block_preserved_with_provenance():
    blocks = [
        _make_block("t1", 3, 1, "table", "Scenario | eGFR | Grade\nT2D | 20-45 | 1A", rec_id="Table 2"),
    ]
    assign_section_hierarchy(blocks)
    sents = classify_blocks_to_sentences(blocks)
    deps = map_context_dependencies(detect_recommendation_boundaries(sents))
    passages = generate_recommendation_passages(sents, deps)

    assert len(passages) == 1
    assert passages[0].page_number == 3
    assert "T2D | 20-45 | 1A" in passages[0].verbatim_text


def test_hyphenation_and_pdf_artifact_cleaning():
    raw = "glomeru-\nlar ﬁltration\u00ad rate and hyperkalae-\nmia"
    cleaned = clean_pdf_text(raw)
    assert cleaned == "glomerular filtration rate and hyperkalaemia"


def test_heading_scoring_and_hierarchy_levels_step4():
    from src.ingest.section_hierarchy import infer_heading_level
    from src.ingest.structure_extractor import KNOWN_HEADINGS, _score_heading_signals

    assert "diagnosis of diabetic kidney disease" in KNOWN_HEADINGS
    assert "surveillance" in KNOWN_HEADINGS

    # All-caps callout/body text must not hijack hierarchy as a heading
    is_h_body, _, _ = _score_heading_signals("ACUTE DECOMPENSATED HEART FAILURE", 10.0, True, 10.0)
    assert is_h_body is False
    is_h_callout, score_callout, _ = _score_heading_signals(
        "ACUTE DECOMPENSATED HEART FAILURE", 12.0, False, 10.0, in_callout=True
    )
    assert is_h_callout is False and score_callout < 0.50

    # All-caps mid-size (+0.5 < diff < +1.5) gets +0.25 instead of +0.45
    _, score_mid, _ = _score_heading_signals("SPECIAL CONSIDERATIONS HERE", 11.0, False, 10.0)
    assert score_mid == 0.25

    # Level 1 requires Chapter N, top-level N, or font_size >= 14.0
    assert infer_heading_level(_make_block("h1", 1, 1, "heading", "Surveillance", font_size=13.5)) == (2, False)
    assert infer_heading_level(_make_block("h2", 1, 2, "heading", "11. Chronic Kidney Disease", font_size=12.0)) == (1, False)
    assert infer_heading_level(_make_block("h3", 1, 3, "heading", "Major Section", font_size=14.0)) == (1, False)
