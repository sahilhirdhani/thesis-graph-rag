from __future__ import annotations

import json
import re
from pathlib import Path
import pymupdf

from src.kg.schema import GUIDELINE_CATALOG, SourcePassageNode

ROOT = Path(__file__).resolve().parents[2]
GUIDELINES_DIR = ROOT / "data" / "guidelines"
OUT_PATH = ROOT / "data" / "processed" / "passages.jsonl"

SECTION_RE = re.compile(
    r"^(Recommendation\s+\d+(?:\.\d+)*|Practice Point\s+\d+(?:\.\d+)*|11\.\d+[a-z]?|1\.\d+\.\d+)\b",
    re.MULTILINE,
)


def clean_text(text: str) -> str:
    text = text.replace("\u00ad", "")  # soft hyphen
    text = re.sub(r"-\s*\n\s*", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def detect_section(raw_text: str, current_section: str) -> str:
    matches = SECTION_RE.findall(raw_text)
    return matches[-1] if matches else current_section


def chunk_page_text(text: str, chunk_size: int = 1200, overlap: int = 200) -> list[str]:
    if len(text) <= chunk_size:
        return [text] if text else []
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        if end < len(text):
            split_at = text.rfind(". ", start + chunk_size // 2, end)
            if split_at != -1:
                end = split_at + 1
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks


def parse_all_guidelines() -> list[SourcePassageNode]:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    passages: list[SourcePassageNode] = []

    for g in GUIDELINE_CATALOG:
        pdf_path = GUIDELINES_DIR / g.source_file
        if not pdf_path.exists():
            raise FileNotFoundError(f"Missing guideline PDF: {pdf_path}")

        doc = pymupdf.open(pdf_path)
        current_section = "FrontMatter"
        g_count = 0

        for page_idx, page in enumerate(doc, start=1):
            raw = page.get_text("text")
            if not raw or not raw.strip():
                continue
            current_section = detect_section(raw, current_section)
            cleaned = clean_text(raw)
            for chunk_idx, chunk in enumerate(chunk_page_text(cleaned), start=1):
                if len(chunk) < 40:
                    continue
                passage_id = f"{g.guideline_id}_p{page_idx}_c{chunk_idx}"
                node = SourcePassageNode(
                    passage_id=passage_id,
                    guideline_id=g.guideline_id,
                    verbatim_text=chunk,
                    section=current_section,
                    page_number=page_idx,
                    source_ref=f"{g.organization} {g.version}, p.{page_idx} ({current_section})",
                )
                passages.append(node)
                g_count += 1

        print(f"[parsed] {g.guideline_id}: {len(doc)} pages -> {g_count} passages")

    with OUT_PATH.open("w", encoding="utf-8") as f:
        for p in passages:
            f.write(p.model_dump_json() + "\n")

    print(f"[saved] {len(passages)} total passages -> {OUT_PATH}")
    return passages


if __name__ == "__main__":
    parse_all_guidelines()
