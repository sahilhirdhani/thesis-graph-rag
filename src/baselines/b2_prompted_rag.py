from __future__ import annotations

from typing import Literal, Optional
from pydantic import BaseModel, Field

from src.baselines.b1_dense_rag import DEFAULT_MODEL, _hits_to_citations
from src.engine.llm_router import cached_structured_llm_call
from src.eval.metrics import DISAGREEMENT_LABELS, SystemPrediction
from src.kg.retriever import retrieve_chroma_hits

DisagreementLabel = Literal[
    "No conflict",
    "Applicability difference",
    "Evidence difference",
    "Context difference",
    "Temporal difference",
    "Genuine disagreement",
    "ABSTAIN",
]


class PromptedRagPayload(BaseModel):
    answer: str
    disagreement_type: Optional[DisagreementLabel] = None
    missing_factors: list[str] = Field(default_factory=list)
    clarification_question: Optional[str] = None
    abstained: bool = False
    uncertainty_preserved: bool = False


def run_b2_prompted_rag(query: str, model: str = DEFAULT_MODEL, use_cache: bool = True) -> SystemPrediction:
    """Baseline 2: Prompted top-8 dense RAG with structured disagreement/clarification prediction."""
    hits = retrieve_chroma_hits(query, top_k=8, use_cache=use_cache)
    citations = _hits_to_citations(hits)

    if not hits:
        return SystemPrediction(
            system_name="B2_prompted_rag",
            predicted_answer="ABSTAIN: No supporting guideline passages found.",
            predicted_disagreement_type="ABSTAIN",
            abstained=True,
            uncertainty_preserved=True,
        )

    context = "\n\n".join(
        f"[{h.get('guideline_id')} p.{h.get('page_number')} | {h.get('section', '')}] {h.get('text', '')[:500]}"
        for h in hits
    )
    allowed_labels = ", ".join(DISAGREEMENT_LABELS)
    prompt = (
        "Analyze the clinical query against the retrieved CKD guideline passages and return valid JSON.\n"
        f"Allowed disagreement_type values (or null if single-guideline / non-conflict): {allowed_labels}.\n"
        "Identify any missing patient factors needed to resolve applicability or guideline differences, "
        "optionally ask one concise clarification_question, set abstained=true if passages do not support an answer, "
        "and set uncertainty_preserved=true when guidelines genuinely conflict or cannot be resolved.\n\n"
        f"Query: {query}\n\nRetrieved Passages:\n{context}"
    )
    payload = cached_structured_llm_call(
        prompt,
        response_model=PromptedRagPayload,
        system_tag="b2_prompted_rag",
        model=model,
        use_cache=use_cache,
        max_tokens=800,
    )

    if payload is None:
        top = hits[0]
        return SystemPrediction(
            system_name="B2_prompted_rag",
            predicted_answer=f"Based on retrieved evidence ({top.get('source_ref', top.get('guideline_id'))}): {top.get('text', '')[:320]}",
            citations=citations,
        )

    questions = [payload.clarification_question.strip()] if payload.clarification_question and payload.clarification_question.strip() else []
    return SystemPrediction(
        system_name="B2_prompted_rag",
        predicted_answer=payload.answer,
        predicted_disagreement_type=payload.disagreement_type,
        predicted_missing_factors=payload.missing_factors,
        clarification_questions=questions,
        citations=[] if payload.abstained else citations,
        abstained=payload.abstained,
        uncertainty_preserved=payload.uncertainty_preserved,
    )
