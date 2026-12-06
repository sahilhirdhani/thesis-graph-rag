from __future__ import annotations

import re
from typing import Callable, Optional

from src.kg.schema import (
    ClassifiedSentence,
    GUIDELINE_CATALOG,
    SentenceDependency,
    SentenceType,
    SourcePassageNode,
)

COREF_RE = re.compile(
    r"\b(this recommendation|these (?:patients|individuals|measurements|people)|"
    r"such (?:individuals|patients)|in this population|in these cases|"
    r"if this occurs|otherwise|however|additionally|moreover)\b",
    re.IGNORECASE,
)

REC_START_RE = re.compile(
    r"^(Recommendation\s+\d+(?:\.\d+)*|Practice Point\s+\d+(?:\.\d+)*|11\.\d+[a-z]?|1\.\d+\.\d+)\b",
    re.IGNORECASE,
)


def estimate_tokens(text: str, tokenizer: Optional[Callable[[str], list[int]]] = None) -> int:
    """Count tokens using a provided tokenizer or a conservative 1.3x word-to-token estimate."""
    if tokenizer is not None:
        return len(tokenizer(text))
    return max(1, int(len(text.split()) * 1.3))


def detect_recommendation_boundaries(
    sentences: list[ClassifiedSentence],
) -> list[list[ClassifiedSentence]]:
    """Stage D: Group sentences into logical recommendation or section units."""
    groups: list[list[ClassifiedSentence]] = []
    current: list[ClassifiedSentence] = []
    current_rec_id: str | None = None
    current_sec_id: str | None = None

    for s in sentences:
        explicit_id_match = REC_START_RE.match(s.text)
        explicit_id = explicit_id_match.group(1) if explicit_id_match else None

        is_new_rec_start = (
            explicit_id is not None and explicit_id != current_rec_id
        ) or (
            s.recommendation_id is not None
            and s.recommendation_id != current_rec_id
            and s.sentence_type in (SentenceType.RECOMMENDATION, SentenceType.CONTRAINDICATION)
        )
        is_section_shift = current_sec_id is not None and s.section_id != current_sec_id

        # If a new standalone recommendation starts without explicit ID inside a different section
        if is_new_rec_start or is_section_shift:
            if current:
                groups.append(current)
            current = [s]
            current_rec_id = explicit_id or s.recommendation_id
            current_sec_id = s.section_id
        else:
            current.append(s)
            if current_rec_id is None and (explicit_id or s.recommendation_id):
                current_rec_id = explicit_id or s.recommendation_id
            if current_sec_id is None:
                current_sec_id = s.section_id

    if current:
        groups.append(current)
    return groups


def map_context_dependencies(
    groups: list[list[ClassifiedSentence]],
) -> list[SentenceDependency]:
    """Stage E: Map explicit QUALIFIES / MONITORING_FOR / EXCEPTION_TO / RATIONALE_FOR links."""
    deps: list[SentenceDependency] = []

    for grp in groups:
        anchor = next(
            (
                s
                for s in grp
                if s.sentence_type in (SentenceType.RECOMMENDATION, SentenceType.CONTRAINDICATION)
            ),
            grp[0],
        )

        for s in grp:
            if s.sentence_id == anchor.sentence_id:
                continue

            has_coref = bool(COREF_RE.search(s.text))
            same_rec = s.recommendation_id is not None and s.recommendation_id == anchor.recommendation_id

            if s.sentence_type == SentenceType.MONITORING:
                rel = "MONITORING_FOR"
                conf = 0.92 if (same_rec or has_coref) else 0.78
            elif s.sentence_type == SentenceType.EXCEPTION:
                rel = "EXCEPTION_TO"
                conf = 0.90 if (same_rec or has_coref) else 0.76
            elif s.sentence_type == SentenceType.CONTRAINDICATION:
                rel = "CONTRAINDICATION_FOR"
                conf = 0.90 if (same_rec or has_coref) else 0.76
            elif s.sentence_type in (SentenceType.CONDITION, SentenceType.POPULATION):
                rel = "QUALIFIES"
                conf = 0.91 if (same_rec or has_coref) else 0.75
            elif s.sentence_type in (SentenceType.RATIONALE, SentenceType.EVIDENCE, SentenceType.DEFINITION):
                rel = "RATIONALE_FOR"
                conf = 0.85 if same_rec else 0.70
            else:
                rel = "CONTEXT_FOR"
                conf = 0.75 if has_coref else 0.58

            deps.append(
                SentenceDependency(
                    source_sentence_id=s.sentence_id,
                    target_sentence_id=anchor.sentence_id,
                    relation_type=rel,  # type: ignore[arg-type]
                    confidence=conf,
                    uncertain=conf < 0.70,
                    evidence="coref+section" if has_coref else "same_recommendation_unit",
                )
            )

    return deps


def _infer_passage_type(grp: list[ClassifiedSentence]) -> str:
    types = {s.sentence_type for s in grp}
    if SentenceType.RECOMMENDATION in types:
        return "RECOMMENDATION"
    if SentenceType.CONTRAINDICATION in types or SentenceType.EXCEPTION in types:
        return "EXCEPTION"
    if SentenceType.MONITORING in types:
        return "MONITORING"
    if types & {SentenceType.RATIONALE, SentenceType.EVIDENCE, SentenceType.DEFINITION}:
        return "SUPPORTING_CONTEXT"
    return "GENERAL"


def _subchunk_sentences_by_tokens(
    grp: list[ClassifiedSentence],
    max_tokens: int,
    tokenizer: Optional[Callable[[str], list[int]]] = None,
) -> list[list[ClassifiedSentence]]:
    """Split an oversized recommendation group at sentence boundaries without truncation."""
    subgroups: list[list[ClassifiedSentence]] = []
    buf: list[ClassifiedSentence] = []
    buf_tokens = 0

    for s in grp:
        s_tok = estimate_tokens(s.text, tokenizer)
        if buf and (buf_tokens + s_tok > max_tokens):
            subgroups.append(buf)
            buf = [s]
            buf_tokens = s_tok
        else:
            buf.append(s)
            buf_tokens += s_tok

    if buf:
        subgroups.append(buf)
    return subgroups


def generate_recommendation_passages(
    sentences: list[ClassifiedSentence],
    dependencies: list[SentenceDependency],
    max_tokens: int = 450,
    tokenizer: Optional[Callable[[str], list[int]]] = None,
) -> list[SourcePassageNode]:
    """Stages F & G: Build context-preserving passages with parent/child token handling."""
    org_map = {g.guideline_id: (g.organization, g.version) for g in GUIDELINE_CATALOG}
    dep_by_source = {d.source_sentence_id: d.model_dump() for d in dependencies}
    groups = detect_recommendation_boundaries(sentences)

    passages: list[SourcePassageNode] = []
    unit_counter = 0

    for grp in groups:
        unit_counter += 1
        first = grp[0]
        g_id = first.guideline_id
        org, ver = org_map.get(g_id, (g_id, ""))
        sec_label = first.section_path[-1] if first.section_path else "Unknown"
        rec_id = next((s.recommendation_id for s in grp if s.recommendation_id), None)
        ptype = _infer_passage_type(grp)

        full_text = " ".join(s.text for s in grp)
        total_tokens = estimate_tokens(full_text, tokenizer)
        grp_deps = [dep_by_source[s.sentence_id] for s in grp if s.sentence_id in dep_by_source]
        has_uncertain = any(s.uncertain for s in grp) or any(d.get("uncertain") for d in grp_deps)

        parent_id = f"{g_id}_p{first.page_number}_u{unit_counter}"
        parent_node = SourcePassageNode(
            passage_id=parent_id,
            guideline_id=g_id,
            verbatim_text=full_text,
            section=sec_label,
            page_number=first.page_number,
            source_ref=f"{org} {ver}, p.{first.page_number} ({sec_label})".strip(),
            section_id=first.section_id,
            section_path=list(first.section_path),
            recommendation_id=rec_id,
            parent_passage_id=None,
            passage_type=ptype,  # type: ignore[arg-type]
            sentence_ids=[s.sentence_id for s in grp],
            dependencies=grp_deps,
            metadata={
                "token_count": total_tokens,
                "is_parent": total_tokens > max_tokens,
                "has_uncertainty": has_uncertain,
                "pages_spanned": sorted({s.page_number for s in grp}),
            },
        )
        passages.append(parent_node)

        # Stage G: If group exceeds max_tokens, emit child passages linked to parent_id
        if total_tokens > max_tokens and len(grp) > 1:
            # Preserve anchor sentence as shared context header if needed
            subgroups = _subchunk_sentences_by_tokens(grp, max_tokens=max_tokens, tokenizer=tokenizer)
            if len(subgroups) > 1:
                for c_idx, sub in enumerate(subgroups, start=1):
                    sub_text = " ".join(s.text for s in sub)
                    sub_deps = [dep_by_source[s.sentence_id] for s in sub if s.sentence_id in dep_by_source]
                    passages.append(
                        SourcePassageNode(
                            passage_id=f"{parent_id}_c{c_idx}",
                            guideline_id=g_id,
                            verbatim_text=sub_text,
                            section=sec_label,
                            page_number=sub[0].page_number,
                            source_ref=f"{org} {ver}, p.{sub[0].page_number} ({sec_label})".strip(),
                            section_id=sub[0].section_id,
                            section_path=list(sub[0].section_path),
                            recommendation_id=rec_id,
                            parent_passage_id=parent_id,
                            passage_type=_infer_passage_type(sub),  # type: ignore[arg-type]
                            sentence_ids=[s.sentence_id for s in sub],
                            dependencies=sub_deps,
                            metadata={
                                "token_count": estimate_tokens(sub_text, tokenizer),
                                "is_parent": False,
                                "child_index": c_idx,
                                "has_uncertainty": any(s.uncertain for s in sub),
                            },
                        )
                    )

    return passages
