from __future__ import annotations

from pathlib import Path
from typing import Callable, Optional

from src.ingest.recommendation_chunker import (
    detect_recommendation_boundaries,
    generate_recommendation_passages,
    map_context_dependencies,
)
from src.ingest.section_hierarchy import assign_section_hierarchy
from src.ingest.sentence_classifier import classify_blocks_to_sentences
from src.ingest.structure_extractor import extract_document_blocks
from src.kg.schema import (
    ClassifiedSentence,
    DocumentBlock,
    GUIDELINE_CATALOG,
    SentenceDependency,
    SentenceType,
    SourcePassageNode,
)

ROOT = Path(__file__).resolve().parents[2]
GUIDELINES_DIR = ROOT / "data" / "guidelines"
PROCESSED_DIR = ROOT / "data" / "processed"
OUT_PATH = PROCESSED_DIR / "passages.jsonl"
BLOCKS_PATH = PROCESSED_DIR / "blocks.jsonl"
SENTENCES_PATH = PROCESSED_DIR / "sentences.jsonl"
DEPS_PATH = PROCESSED_DIR / "dependencies.jsonl"


def _write_jsonl(path: Path, items: list) -> None:
    with path.open("w", encoding="utf-8") as f:
        for item in items:
            f.write(item.model_dump_json() + "\n")


def parse_all_guidelines(
    max_tokens: int = 450,
    use_llm: bool = False,
    llm_classifier: Optional[Callable[[str], tuple[SentenceType, float]]] = None,
    extract_tables: bool = True,
) -> list[SourcePassageNode]:
    """Run Stages A-G across GUIDELINE_CATALOG and write passages + intermediate artifacts."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    all_blocks: list[DocumentBlock] = []
    all_sentences: list[ClassifiedSentence] = []
    all_deps: list[SentenceDependency] = []
    all_passages: list[SourcePassageNode] = []

    for g in GUIDELINE_CATALOG:
        pdf_path = GUIDELINES_DIR / g.source_file
        if not pdf_path.exists():
            raise FileNotFoundError(f"Missing guideline PDF: {pdf_path}")

        blocks = extract_document_blocks(pdf_path, g.guideline_id, extract_tables=extract_tables)
        blocks = assign_section_hierarchy(blocks)
        sentences = classify_blocks_to_sentences(blocks, use_llm=use_llm, llm_classifier=llm_classifier)
        groups = detect_recommendation_boundaries(sentences)
        deps = map_context_dependencies(groups)
        passages = generate_recommendation_passages(sentences, deps, max_tokens=max_tokens)

        all_blocks.extend(blocks)
        all_sentences.extend(sentences)
        all_deps.extend(deps)
        all_passages.extend(passages)

        print(
            f"[parsed] {g.guideline_id}: {len(blocks)} blocks -> "
            f"{len(sentences)} sentences -> {len(passages)} passages"
        )

    _write_jsonl(BLOCKS_PATH, all_blocks)
    _write_jsonl(SENTENCES_PATH, all_sentences)
    _write_jsonl(DEPS_PATH, all_deps)
    _write_jsonl(OUT_PATH, all_passages)

    print(
        f"[saved] {len(all_passages)} passages -> {OUT_PATH} "
        f"(+ blocks/sentences/dependencies artifacts)"
    )
    return all_passages


if __name__ == "__main__":
    parse_all_guidelines()
