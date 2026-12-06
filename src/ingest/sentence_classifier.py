from __future__ import annotations

import re
from typing import Callable, Optional

from src.kg.schema import ClassifiedSentence, DocumentBlock, SentenceType

# Protect abbreviations and decimal numbers before sentence splitting
_ABBREV_MAP = {
    "e.g.": "e<DOT>g<DOT>",
    "i.e.": "i<DOT>e<DOT>",
    "vs.": "vs<DOT>",
    "et al.": "et al<DOT>",
    "Fig.": "Fig<DOT>",
    "No.": "No<DOT>",
    "Dr.": "Dr<DOT>",
    "approx.": "approx<DOT>",
    "min.": "min<DOT>",
}

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9•(])")
_REC_ID_INLINE_RE = re.compile(
    r"^(Recommendation\s+\d+(?:\.\d+)*|Practice Point\s+\d+(?:\.\d+)*|11\.\d+[a-z]?|1\.\d+\.\d+)\b",
    re.IGNORECASE,
)

# Deterministic classification patterns
_PATTERNS: list[tuple[SentenceType, re.Pattern[str], float]] = [
    (
        SentenceType.CONTRAINDICATION,
        re.compile(
            r"\b(contraindicated|do not offer|do not use|should not be started|avoid(?:ed)? in|"
            r"not recommended|discontinue(?:d)? when|stop\s+(?:renin|sglt|ace|arb))\b",
            re.IGNORECASE,
        ),
        0.92,
    ),
    (
        SentenceType.EXCEPTION,
        re.compile(
            r"\b(unless|except\b|if\s+.*develops|temporarily withhold|withhold(?:ing)?\s+treatment|"
            r"reconsider|reduce\s+the\s+dose|do not modify the dose|excluded|excludes)\b",
            re.IGNORECASE,
        ),
        0.88,
    ),
    (
        SentenceType.MONITORING,
        re.compile(
            r"\b(monitor(?:ing)?|recheck|repeat\s+(?:these|measurements|testing)|assess\s+(?:annually|within|every)|"
            r"follow[- ]up|check\s+(?:serum|bp|potassium|creatinine|egfr)|within\s+\d+[-–]\d+\s+(?:days|weeks))\b",
            re.IGNORECASE,
        ),
        0.90,
    ),
    (
        SentenceType.RECOMMENDATION,
        re.compile(
            r"\b(we recommend|we suggest|is recommended|are recommended|should be\s+(?:assessed|initiated|referred|maintained|aimed)|"
            r"offer\s+an?\b|consider\s+(?:initiating|using|offering|reducing|referring)|aim\s+for)\b",
            re.IGNORECASE,
        ),
        0.93,
    ),
    (
        SentenceType.CONDITION,
        re.compile(
            r"\b(if\s+|when\s+|provided\s+that|in\s+individuals\s+with\s+.*(?:egfr|acr|uacr|hb|potassium|bp|sbp|>=|<=|<|>)|"
            r"egfr\s*(?:of\s*)?(?:>=|<=|<|>|below|above|\d+[-–]\d+)|u?acr\s*(?:of\s*)?(?:>=|<=|<|>|\d+)|despite\s+max)\b",
            re.IGNORECASE,
        ),
        0.85,
    ),
    (
        SentenceType.POPULATION,
        re.compile(
            r"\b(in\s+(?:adults|children|young people|people|patients|nonpregnant|older adults)\s+with|"
            r"this recommendation\s+(?:particularly\s+)?applies\s+to|for\s+people\s+with\s+(?:type\s+[12]\s+diabetes|ckd|non-dialysis))\b",
            re.IGNORECASE,
        ),
        0.84,
    ),
    (
        SentenceType.EVIDENCE,
        re.compile(
            r"\b(meta-analysis|randomised|randomized|rct|clinical trial|placebo-controlled|"
            r"credence|dapa-ckd|empa-kidney|sprint|grade\s+[12][a-d]?|certainty of evidence)\b",
            re.IGNORECASE,
        ),
        0.87,
    ),
    (
        SentenceType.RATIONALE,
        re.compile(
            r"\b(rationale|because\b|places\s+high\s+value|committee\s+agreed|the\s+work\s+group|"
            r"to\s+mitigate\s+risk|to\s+slow\s+ckd\s+progression|to\s+reduce\s+(?:risk|cardiovascular|the\s+risk))\b",
            re.IGNORECASE,
        ),
        0.80,
    ),
    (
        SentenceType.DEFINITION,
        re.compile(
            r"\b(is\s+defined\s+as|refers\s+to|categories\s+are\s+defined|meaning\b)\b",
            re.IGNORECASE,
        ),
        0.85,
    ),
]


def split_sentences(text: str) -> list[str]:
    """Split paragraph text into sentences while protecting abbreviations and decimals."""
    if not text.strip():
        return []

    protected = text
    for abbr, token in _ABBREV_MAP.items():
        protected = protected.replace(abbr, token)
    # Protect decimals like 1.73, 0.8, 3.4.1
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", protected)

    raw_parts = _SENTENCE_SPLIT_RE.split(protected)
    sentences: list[str] = []
    for part in raw_parts:
        restored = part.replace("<DOT>", ".").strip()
        if restored:
            sentences.append(restored)
    return sentences


def classify_sentence_deterministic(text: str) -> tuple[SentenceType, float, bool]:
    for stype, pat, conf in _PATTERNS:
        if pat.search(text):
            return stype, conf, False
    return SentenceType.OTHER, 0.50, True


def classify_blocks_to_sentences(
    blocks: list[DocumentBlock],
    use_llm: bool = False,
    llm_classifier: Optional[Callable[[str], tuple[SentenceType, float]]] = None,
) -> list[ClassifiedSentence]:
    """Stage C: Segment DocumentBlocks into ClassifiedSentence objects."""
    sentences: list[ClassifiedSentence] = []
    sent_counter = 0

    for blk in blocks:
        if blk.block_type == "heading":
            continue

        # Keep table rows intact as structured sentences rather than splitting on periods
        raw_sents = [blk.text] if blk.block_type == "table" else split_sentences(blk.text)

        for s_text in raw_sents:
            sent_counter += 1
            rec_id = blk.recommendation_id
            m = _REC_ID_INLINE_RE.match(s_text)
            if m:
                rec_id = m.group(1)

            stype, conf, uncertain = classify_sentence_deterministic(s_text)
            if stype == SentenceType.OTHER and use_llm and llm_classifier is not None:
                stype, conf = llm_classifier(s_text)
                uncertain = conf < 0.70

            sentences.append(
                ClassifiedSentence(
                    sentence_id=f"{blk.guideline_id}_p{blk.page_number}_s{sent_counter}",
                    text=s_text,
                    sentence_type=stype,
                    guideline_id=blk.guideline_id,
                    section_id=blk.section_id,
                    section_path=list(blk.section_path),
                    page_number=blk.page_number,
                    recommendation_id=rec_id,
                    confidence=conf,
                    uncertain=uncertain,
                    block_type=blk.block_type,
                )
            )

    return sentences
