from __future__ import annotations

from src.engine.llm_router import cached_llm_call
from src.eval.metrics import CitationRef, SystemPrediction
from src.kg.retriever import retrieve_chroma_hits

DEFAULT_MODEL = "ollama_chat/qwen2.5:7b"


def _hits_to_citations(hits: list[dict]) -> list[CitationRef]:
    citations: list[CitationRef] = []
    seen: set[tuple[str, int]] = set()
    for h in hits:
        key = (h.get("guideline_id", ""), int(h.get("page_number", 0) or 0))
        if key in seen:
            continue
        seen.add(key)
        citations.append(
            CitationRef(
                guideline_id=key[0],
                page_number=key[1] or None,
                section=h.get("section", ""),
                passage_id=h.get("passage_id", ""),
            )
        )
    return citations


def run_b1_dense_rag(query: str, model: str = DEFAULT_MODEL, use_cache: bool = True) -> SystemPrediction:
    """Baseline 1: Standard top-5 dense ChromaDB retrieval + single LLM synthesis with citations."""
    hits = retrieve_chroma_hits(query, top_k=5, use_cache=use_cache)
    citations = _hits_to_citations(hits)

    if not hits:
        return SystemPrediction(
            system_name="B1_dense_rag",
            predicted_answer="Insufficient retrieved evidence to answer the query.",
            citations=[],
            abstained=True,
        )

    context = "\n\n".join(
        f"[{h.get('source_ref') or h.get('guideline_id')}] {h.get('text', '')[:500]}"
        for h in hits
    )
    prompt = (
        "Answer the clinical guideline question strictly using the retrieved passages below. "
        "Include guideline and page citations in your answer.\n\n"
        f"Question: {query}\n\nRetrieved Passages:\n{context}\n\nAnswer:"
    )
    answer = cached_llm_call(
        prompt,
        system_tag="b1_dense_rag",
        model=model,
        use_cache=use_cache,
        max_tokens=320,
    )
    if not answer:
        top = hits[0]
        answer = f"Based on retrieved evidence ({top.get('source_ref', top.get('guideline_id'))}): {top.get('text', '')[:320]}"

    return SystemPrediction(
        system_name="B1_dense_rag",
        predicted_answer=answer,
        citations=citations,
    )
