from __future__ import annotations

import re
import statistics
from pathlib import Path
from typing import Any
import pymupdf
from tqdm import tqdm

from src.kg.schema import DocumentBlock

# Heading & recommendation ID patterns across KDIGO, NICE, ADA, UKKA
REC_ID_PATTERNS = [
    re.compile(r"^(Recommendation\s+\d+(?:\.\d+)*)\b", re.IGNORECASE),
    re.compile(r"^(Practice Point\s+\d+(?:\.\d+)*)\b", re.IGNORECASE),
    re.compile(r"^(11\.\d+[a-z]?)\b"),
    re.compile(r"^(1\.\d+\.\d+)\b"),
]

HEADING_NUMBER_RE = re.compile(
    r"^(?:Chapter\s+\d+|Section\s+\d+|\d+(?:\.\d+){0,3})\s+[A-Z]"
)
KNOWN_HEADINGS = {
    "recommendations",
    "screening",
    "treatment",
    "rationale",
    "key information",
    "special considerations",
    "pediatric considerations",
    "monitoring",
    "blood pressure control",
    "treating hypertension",
    "sglt2 inhibitors",
    "mineralocorticoid receptor antagonists",
    "lifestyle advice",
    "dietary interventions",
    "low-protein diets",
    "recommendations for use",
    "recommendations for implementation",
    "diabetic ketoacidosis",
    "hypoglycaemia",
    "assessment of albuminuria and estimated glomerular filtration rate",
    "diagnosis of diabetic kidney disease",
    "staging of chronic kidney disease",
    "surveillance",
    "interventions",
    "glycemic management",
    "cardiovascular disease and blood pressure",
    "referral to a nephrologist",
}


def clean_pdf_text(text: str) -> str:
    """Clean soft hyphens, line-break hyphenation, ligatures, and excess whitespace."""
    text = text.replace("\u00ad", "")
    text = text.replace("\ufb01", "fi").replace("\ufb02", "fl")
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def detect_recommendation_id(text: str) -> str | None:
    for pat in REC_ID_PATTERNS:
        m = pat.match(text.strip())
        if m:
            return m.group(1)
    return None


def _is_bold_font(flags: int, font_name: str) -> bool:
    # PyMuPDF font flag bit 4 (16) indicates bold
    if flags & 16:
        return True
    lower = font_name.lower()
    return any(tok in lower for tok in ("bold", "heavy", "black", "demi", "semibold"))


def _score_heading_signals(
    text: str,
    font_size: float,
    is_bold: bool,
    body_median_size: float,
    in_callout: bool = False,
) -> tuple[bool, float, bool]:
    """Multi-signal heading detector: font size, weight, numbering, known titles, length."""
    stripped = text.strip()
    if not stripped or len(stripped) > 180:
        return False, 0.0, False

    # Reject short axis/figure fragments like "b a" or single symbols unless valid numbering
    tokens = stripped.split()
    if len(tokens) <= 2 and all(len(t) <= 2 for t in tokens) and not HEADING_NUMBER_RE.match(stripped):
        return False, 0.0, False

    score = 0.0
    if body_median_size > 0 and font_size >= body_median_size + 1.2:
        score += 0.45
    if is_bold:
        score += 0.25
    if HEADING_NUMBER_RE.match(stripped):
        score += 0.35
    if stripped.lower().rstrip(":") in KNOWN_HEADINGS:
        score += 0.45
    if stripped.isupper() and 2 <= len(tokens) <= 10 and any(len(t) >= 4 for t in tokens):
        if not in_callout and (body_median_size <= 0 or font_size > body_median_size + 0.5):
            if body_median_size > 0 and font_size >= body_median_size + 1.5:
                score += 0.45
            else:
                score += 0.25

    # Penalize full prose sentences ending with a period unless numbered heading
    if stripped.endswith(".") and not HEADING_NUMBER_RE.match(stripped) and len(tokens) > 10:
        score -= 0.35

    is_heading = score >= 0.50
    uncertain = 0.35 <= score < 0.60
    return is_heading, round(max(0.0, min(1.0, score)), 2), uncertain


def _extract_tables_on_page(
    page: pymupdf.Page,
    guideline_id: str,
    page_number: int,
    start_order: int,
) -> tuple[list[DocumentBlock], list[tuple[float, float, float, float]]]:
    table_blocks: list[DocumentBlock] = []
    table_bboxes: list[tuple[float, float, float, float]] = []
    if not hasattr(page, "find_tables"):
        return table_blocks, table_bboxes

    try:
        finder = page.find_tables()
        tables = finder.tables if finder else []
    except Exception:
        return table_blocks, table_bboxes

    for idx, tbl in enumerate(tables, start=1):
        try:
            rows = tbl.extract()
        except Exception:
            continue
        if not rows:
            continue
        cleaned_rows: list[str] = []
        for row in rows:
            cells = [clean_pdf_text(str(c)) if c is not None else "" for c in row]
            if any(cells):
                cleaned_rows.append(" | ".join(cells))
        if not cleaned_rows:
            continue
        bbox = list(tbl.bbox) if getattr(tbl, "bbox", None) else [0.0, 0.0, 0.0, 0.0]
        table_bboxes.append(tuple(bbox))  # type: ignore[arg-type]
        table_blocks.append(
            DocumentBlock(
                block_id=f"{guideline_id}_p{page_number}_t{idx}",
                guideline_id=guideline_id,
                page_number=page_number,
                block_order=start_order + idx,
                block_type="table",
                text="\n".join(cleaned_rows),
                font_size=0.0,
                is_bold=False,
                bbox=[float(x) for x in bbox],
                heading_confidence=1.0,
            )
        )
    return table_blocks, table_bboxes


def _overlaps_table(bbox: list[float], table_bboxes: list[tuple[float, float, float, float]]) -> bool:
    if len(bbox) != 4:
        return False
    x0, y0, x1, y1 = bbox
    for tx0, ty0, tx1, ty1 in table_bboxes:
        if x0 < tx1 and x1 > tx0 and y0 < ty1 and y1 > ty0:
            return True
    return False


def extract_document_blocks(
    pdf_path: Path,
    guideline_id: str,
    extract_tables: bool = True,
) -> list[DocumentBlock]:
    """Stage A: Extract ordered, layout-aware DocumentBlock objects from a PDF."""
    doc = pymupdf.open(pdf_path)
    all_blocks: list[DocumentBlock] = []

    # First pass: estimate body font size across first ~20 pages
    sample_sizes: list[float] = []
    for p in doc[: min(20, len(doc))]:
        pdict: dict[str, Any] = p.get_text("dict")
        for b in pdict.get("blocks", []):
            if b.get("type") != 0:
                continue
            for line in b.get("lines", []):
                for span in line.get("spans", []):
                    if span.get("text", "").strip():
                        sample_sizes.append(float(span.get("size", 10.0)))
    body_median_size = statistics.median(sample_sizes) if sample_sizes else 10.0

    for page_idx, page in enumerate(tqdm(doc, desc=f"[pdf] {guideline_id}", unit="page"), start=1):
        pdict = page.get_text("dict")
        raw_blocks = pdict.get("blocks", [])

        table_blocks, table_bboxes = (
            _extract_tables_on_page(page, guideline_id, page_idx, start_order=1000)
            if extract_tables
            else ([], [])
        )

        page_text_blocks: list[DocumentBlock] = []
        order_counter = 0

        for b in raw_blocks:
            if b.get("type") != 0:
                continue
            bbox = [float(x) for x in b.get("bbox", [0.0, 0.0, 0.0, 0.0])]
            if table_bboxes and _overlaps_table(bbox, table_bboxes):
                continue

            line_texts: list[str] = []
            span_sizes: list[float] = []
            bold_chars = 0
            total_chars = 0

            for line in b.get("lines", []):
                parts: list[str] = []
                for span in line.get("spans", []):
                    stext = span.get("text", "")
                    if not stext:
                        continue
                    parts.append(stext)
                    n = len(stext.strip())
                    if n > 0:
                        span_sizes.append(float(span.get("size", body_median_size)))
                        total_chars += n
                        if _is_bold_font(int(span.get("flags", 0)), str(span.get("font", ""))):
                            bold_chars += n
                joined = "".join(parts).strip()
                if joined:
                    line_texts.append(joined)

            raw_block_text = "\n".join(line_texts).strip()
            cleaned = clean_pdf_text(raw_block_text)
            if len(cleaned) < 3:
                continue

            # Skip common running headers/footers
            if re.match(r"^(Page \d+ of \d+|© NICE|Diabetes Care Volume)", cleaned, re.IGNORECASE):
                continue

            avg_size = statistics.median(span_sizes) if span_sizes else body_median_size
            is_bold = (bold_chars / max(1, total_chars)) >= 0.6
            is_heading, h_conf, h_uncertain = _score_heading_signals(
                cleaned, avg_size, is_bold, body_median_size
            )
            rec_id = detect_recommendation_id(cleaned)

            order_counter += 1
            page_text_blocks.append(
                DocumentBlock(
                    block_id=f"{guideline_id}_p{page_idx}_b{order_counter}",
                    guideline_id=guideline_id,
                    page_number=page_idx,
                    block_order=order_counter,
                    block_type="heading" if is_heading else "paragraph",
                    text=cleaned,
                    font_size=round(avg_size, 2),
                    is_bold=is_bold,
                    bbox=bbox,
                    heading_confidence=h_conf if is_heading or h_uncertain else 1.0,
                    heading_uncertain=h_uncertain,
                    recommendation_id=rec_id,
                )
            )

        # Combine text blocks and table blocks in vertical reading order (y0)
        combined = page_text_blocks + table_blocks
        combined.sort(key=lambda blk: (blk.bbox[1] if len(blk.bbox) == 4 else 0.0, blk.block_order))
        for idx, blk in enumerate(combined, start=1):
            blk.block_order = idx
        all_blocks.extend(combined)

    return all_blocks
