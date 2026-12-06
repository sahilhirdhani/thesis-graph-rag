from __future__ import annotations

import re
from src.ingest.structure_extractor import KNOWN_HEADINGS
from src.kg.schema import DocumentBlock

NESTED_NUM_RE = re.compile(r"^(?:Chapter|Section)?\s*(\d+(?:\.\d+)*[a-z]?)\b", re.IGNORECASE)


def infer_heading_level(block: DocumentBlock) -> tuple[int, bool]:
    """Infer hierarchy depth (1=top section, 2=subsection, 3=subsubsection) + uncertainty."""
    text = block.text.strip()
    if re.match(r"^Chapter\s+\d+\b", text, re.IGNORECASE):
        return 1, False

    m = NESTED_NUM_RE.match(text)
    if m:
        num_str = m.group(1)
        depth = min(4, num_str.count(".") + 1)
        return depth, False

    if re.match(r"^(Recommendation|Practice Point)\s+\d+", text, re.IGNORECASE):
        return 3, False

    if block.font_size >= 14.0:
        return 1, block.heading_uncertain
    if text.lower().rstrip(":") in KNOWN_HEADINGS:
        return 2, False
    return 2, True


def assign_section_hierarchy(blocks: list[DocumentBlock]) -> list[DocumentBlock]:
    """Stage B: Build Document -> Section -> Subsection hierarchy across pages."""
    stack: list[tuple[int, str, str]] = []  # (level, section_id, title)
    current_rec_id: str | None = None

    for blk in blocks:
        if blk.block_type == "heading":
            level, level_uncertain = infer_heading_level(blk)
            blk.heading_level = level
            blk.heading_uncertain = blk.heading_uncertain or level_uncertain

            while stack and stack[-1][0] >= level:
                stack.pop()

            sec_slug = re.sub(r"[^a-zA-Z0-9.]+", "_", blk.text[:48]).strip("_")
            sec_id = f"{blk.guideline_id}_sec_{sec_slug}"
            stack.append((level, sec_id, blk.text[:100]))

            # A top-level section resets any previous recommendation_id
            if level <= 2 and not blk.recommendation_id:
                current_rec_id = None

        if blk.recommendation_id:
            current_rec_id = blk.recommendation_id

        if stack:
            blk.section_id = stack[-1][1]
            blk.section_path = [item[2] for item in stack]
        else:
            blk.section_id = f"{blk.guideline_id}_sec_FrontMatter"
            blk.section_path = ["FrontMatter"]

        if not blk.recommendation_id and current_rec_id and blk.block_type != "heading":
            blk.recommendation_id = current_rec_id

    return blocks
