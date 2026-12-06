from __future__ import annotations

from collections import Counter
import json
import math
from pathlib import Path
import re
from typing import Any, Optional
from pydantic import BaseModel, Field

from src.engine.conflict import (
    ConflictResult,
    PatientProfile,
    _canonical_factor,
    _condition_has_source_support,
    _numeric_values,
    normalize_boolean_value,
    _to_float,
    classify_disagreement,
    evaluate_recommendation,
    is_patient_fact_condition,
)
from src.engine.llm_router import cached_llm_call
from src.eval.metrics import CitationRef, SystemPrediction
from src.ingest.knowledge_extractor import extract_conditions_from_text
from src.kg.retriever import retrieve_hybrid_context
from src.kg.schema import GUIDELINE_CATALOG, PatientStateValue

ROOT = Path(__file__).resolve().parents[2]
BUNDLE_PATH = ROOT / "data" / "processed" / "knowledge_bundle.json"

class ClarificationDecision(BaseModel):
    selected_factor: Optional[str] = None
    threshold_hint: str = ""
    relevant_condition: str = ""
    why_needed: str = ""
    question: Optional[str] = None
    is_decisive: bool = False
    decision_sensitivity_score: float = 0.0
    candidate_scores: dict[str, float] = Field(default_factory=dict)


class ClarificationSessionState(BaseModel):
    query: str
    profile: PatientProfile
    competing_recs: list[tuple[dict[str, Any], list[dict[str, Any]]]] = Field(default_factory=list)
    disagreement_type: Optional[str] = None
    asked_factors: list[str] = Field(default_factory=list)
    current_factor: Optional[str] = None
    citations: list[dict[str, Any]] = Field(default_factory=list)
    history: list[dict[str, Any]] = Field(default_factory=list)
    max_turns: int = 3
    pending_question: Optional[str] = None


def _condition_factor(condition: dict[str, Any]) -> str:
    return _canonical_factor(condition.get("factor_id") or condition.get("attribute"))


def _factor_conditions(factor: str, conditions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        condition for condition in conditions
        if _condition_factor(condition) == _canonical_factor(factor)
        and condition.get("role") != "context"
    ]


def _factor_kind(factor: str, conditions: list[dict[str, Any]]) -> str:
    values = _factor_conditions(factor, conditions)
    if any(
        condition.get("operator") in {">", ">=", "<", "<=", "between"}
        or bool(
            re.fullmatch(
                r"\s*-?\d+(?:\.\d+)?\s*",
                str(condition.get("normalized_value") or condition.get("value") or ""),
            )
        )
        for condition in values
    ):
        return "numeric"
    if values and all(
        str(condition.get("normalized_value") or condition.get("value") or "").strip().lower()
        in {"true", "false", "yes", "no", "y", "n", "present", "absent", "positive", "negative", "active", "inactive", "1", "0"}
        for condition in values
    ):
        return "boolean"
    return "categorical"


def _factor_label(factor: str, conditions: Optional[list[dict[str, Any]]] = None) -> str:
    for condition in _factor_conditions(factor, conditions or []):
        attribute = condition.get("attribute")
        if attribute:
            return str(attribute).replace("_", " ")
    return factor.replace("_", " ")


def generate_factor_probes(
    factor: str,
    conditions: list[dict[str, Any]],
    factor_metadata: Optional[dict[str, dict[str, Any]]] = None,
) -> list[Any]:
    """Derive answer probes from the selected factor's KG values and operators."""
    meta = (factor_metadata or {}).get(factor, {})
    factor_conditions = _factor_conditions(factor, conditions)
    if not factor_conditions:
        return []

    if meta.get("type", _factor_kind(factor, conditions)) == "numeric":
        probes: list[float] = []
        for c in factor_conditions:
            raw = str(c.get("normalized_value") or c.get("value") or "")
            if c.get("operator") == "between":
                raw_numbers = [str(value) for value in _numeric_values(raw)]
            else:
                raw_numbers = [str(value) for value in _numeric_values(raw)[:1]]
            numbers = [float(value) for value in raw_numbers]
            if not numbers:
                continue
            precision = max((len(value.partition(".")[2]) for value in raw_numbers), default=0)
            step = float(meta.get("step", 10 ** -precision))
            if c.get("operator") == "between" and len(numbers) >= 2:
                low, high = numbers[0], numbers[1]
                probes.extend([low - step, low, (low + high) / 2.0, high, high + step])
            else:
                boundary = numbers[0]
                probes.extend([boundary - step, boundary, boundary + step])
        return sorted({round(value, 6) for value in probes if math.isfinite(value)})

    domain_values = [
        str(condition.get("normalized_value") or condition.get("value") or "").strip()
        for condition in factor_conditions
        if condition.get("normalized_value") or condition.get("value")
    ]
    domain_values = [
        normalize_boolean_value(value) or value
        for value in domain_values
    ]
    domain_values.extend(meta.get("domain", []))
    domain_values = list(dict.fromkeys(domain_values))
    if _factor_kind(factor, conditions) == "boolean":
        domain_values.extend(["true", "false"])
    elif len(domain_values) == 1:
        domain_values.append("__other__")
    return list(dict.fromkeys(domain_values))


def select_decisive_factor(
    competing_recs: list[tuple[dict[str, Any], list[dict[str, Any]]]],
    diff_conditions: list[dict[str, Any]],
    profile: PatientProfile,
    excluded_factors: Optional[set[str]] = None,
) -> ClarificationDecision:
    """Rank unknown facts by deterministic sensitivity across KG-derived representative values."""
    excluded = {_canonical_factor(factor) for factor in (excluded_factors or set())}
    candidate_factors = sorted(
        {
            _condition_factor(c)
            for c in diff_conditions
            if (c.get("factor_id") or c.get("attribute"))
            and c.get("role") != "context"
            and is_patient_fact_condition(c)
            and _condition_factor(c) not in excluded
        }
    )
    missing_candidates = [
        f for f in candidate_factors if profile.state_of(f) in (PatientStateValue.UNKNOWN, PatientStateValue.CONFLICTING)
    ]

    if not missing_candidates or not competing_recs:
        return ClarificationDecision(is_decisive=False)

    scores: dict[str, float] = {}
    hints: dict[str, str] = {}
    cond_desc: dict[str, str] = {}

    for f in missing_candidates:
        probes = generate_factor_probes(f, diff_conditions)
        if not probes:
            continue

        outcome_vectors: list[tuple[str, ...]] = []
        resolved_probe_count = 0
        for val in probes:
            sim_profile = profile.with_update(f, val)
            vec = tuple(evaluate_recommendation(conds, sim_profile) for _, conds in competing_recs)
            outcome_vectors.append(vec)
            applicable_count = vec.count("APPLICABLE")
            if "INDETERMINATE" not in vec and applicable_count == 1:
                resolved_probe_count += 1

        distinct_outcomes = Counter(outcome_vectors)
        if len(distinct_outcomes) <= 1:
            continue

        # Probe counts are not probabilities; this score is only a deterministic ranking heuristic.
        resolved_coverage = resolved_probe_count / len(probes)
        outcome_diversity = len(distinct_outcomes) / len(probes)
        sensitivity_score = round(0.5 * resolved_coverage + 0.5 * outcome_diversity, 4)

        scores[f] = sensitivity_score
        matching_conds = [
            c for c in diff_conditions
            if _condition_factor(c) == f
        ]
        if matching_conds:
            c0 = matching_conds[0]
            unit = c0.get("normalized_unit") or c0.get("unit") or ""
            val_str = c0.get("normalized_value") or c0.get("value")
            hints[f] = f"{c0.get('operator', '')} {val_str} {unit}".strip()
            cond_desc[f] = f"{c0.get('role', 'inclusion')}: {f} {hints[f]}"

    if not scores:
        return ClarificationDecision(is_decisive=False, candidate_scores={})

    best_factor = max(scores, key=lambda k: scores[k])
    actions_str = ", ".join(r.get("action", "") for r, _ in competing_recs if r.get("action"))
    return ClarificationDecision(
        selected_factor=best_factor,
        threshold_hint=hints.get(best_factor, ""),
        relevant_condition=cond_desc.get(best_factor, ""),
        why_needed=f"Resolves applicability uncertainty for {actions_str}" if actions_str else "Resolves recommendation applicability",
        is_decisive=True,
        decision_sensitivity_score=scores[best_factor],
        candidate_scores=scores,
    )


def verbalize_question(
    factor_key: str,
    threshold_hint: str,
    query: str,
    affected_actions: Optional[list[str]] = None,
    why_needed: str = "",
    use_llm: bool = True,
    conditions: Optional[list[dict[str, Any]]] = None,
) -> str:
    """Algorithm 4 (LLM side): Convert KG-selected factor + clinical context into a natural question."""
    label = _factor_label(factor_key, conditions)
    ftype = _factor_kind(factor_key, conditions or [])
    unique_actions = list(dict.fromkeys(a for a in (affected_actions or []) if a))
    actions_txt = " / ".join(unique_actions)

    if ftype == "boolean":
        fallback = f"Does the patient have {label}?"
    elif ftype == "categorical":
        fallback = f"What is the patient's {label}?"
    else:
        fallback = (
            f"What is the patient's {label} ({threshold_hint})?"
            if threshold_hint
            else f"What is the patient's {label}?"
        )

    if not use_llm:
        return fallback

    prompt = (
        "You are phrasing ONE concise, natural clinical clarification question based strictly on the KG selection below.\n"
        "Do NOT invent new criteria or ask about anything else.\n"
        f"Original query: {query}\n"
        f"Selected factor: {label}\n"
        f"Relevant threshold/condition: {threshold_hint or 'presence/status'}\n"
        f"Affected recommendations: {actions_txt or 'guideline recommendation'}\n"
        f"Why needed: {why_needed or 'Resolves recommendation applicability'}\n"
        "Single concise question:"
    )
    llm_q = cached_llm_call(prompt, system_tag="clarify_verbalizer", max_tokens=90)
    return llm_q if llm_q else fallback


def _parse_user_answer(
    factor_key: str,
    raw_answer: Any,
    conditions: Optional[list[dict[str, Any]]] = None,
) -> tuple[bool, Any, str]:
    """Validate and normalize a clarification answer using the selected KG condition type."""
    if raw_answer is None or str(raw_answer).strip().lower() in ("", "unknown", "idk", "not sure"):
        return False, None, "Value remains unknown."

    s = str(raw_answer).strip()
    ftype = _factor_kind(factor_key, conditions or [])
    if ftype == "numeric":
        match = re.fullmatch(r"\s*(-?\d+(?:\.\d+)?)\s*([a-zA-Z/%0-9.^-]*)\s*", s)
        if not match:
            return False, None, f"Could not parse numeric value for {factor_key} from '{s}'."
        num = float(match.group(1))
        answer_unit = match.group(2).lower().replace(" ", "")
        target_units = {
            str(condition.get("normalized_unit") or condition.get("unit") or "").lower().replace(" ", "")
            for condition in (conditions or [])
            if condition.get("normalized_unit") or condition.get("unit")
        }
        target_unit = next(iter(target_units)) if len(target_units) == 1 else ""
        if answer_unit and target_unit and answer_unit != target_unit:
            factor = _canonical_factor(factor_key)
            if factor == "uacr" and answer_unit == "mg/g" and target_unit == "mg/mmol":
                num /= 8.84
            elif factor == "uacr" and answer_unit == "mg/mmol" and target_unit == "mg/g":
                num *= 8.84
            else:
                return False, None, f"Unit '{answer_unit}' does not match expected unit '{target_unit}' for {factor_key}."
        return True, num, ""

    if ftype == "boolean":
        boolean = normalize_boolean_value(s)
        if boolean is not None:
            return True, boolean, ""
        return False, None, f"Expected yes/no (true/false) for {factor_key}, got '{s}'."

    return True, s, ""


def re_evaluate_after_answer(
    competing_recs: list[tuple[dict[str, Any], list[dict[str, Any]]]],
    profile: PatientProfile,
    factor_key: str,
    user_answer: Any,
    conflict_type: str = "Applicability difference",
) -> dict[str, Any]:
    """Algorithm 5: Update patient state, re-evaluate applicability, preserve genuine uncertainty."""
    factor_conditions = [
        condition
        for _, conditions in competing_recs
        for condition in conditions
        if _condition_factor(condition) == factor_key
    ]
    ok, parsed_val, err = _parse_user_answer(factor_key, user_answer, factor_conditions)
    updated = profile.with_update(factor_key, parsed_val) if ok else profile
    applicable: list[dict[str, Any]] = []
    indeterminate: list[dict[str, Any]] = []

    for rec, conds in competing_recs:
        status = evaluate_recommendation(conds, updated)
        if status == "APPLICABLE":
            applicable.append(rec)
        elif status == "INDETERMINATE":
            indeterminate.append(rec)

    if conflict_type == "Genuine disagreement":
        return {
            "applicable": applicable,
            "indeterminate": indeterminate,
            "updated_profile": updated,
            "uncertainty_preserved": True,
            "validation_error": err,
            "summary": "Guidelines genuinely disagree under comparable conditions; uncertainty preserved.",
        }

    if len(applicable) == 1 and not indeterminate:
        winner = applicable[0]
        return {
            "applicable": applicable,
            "indeterminate": [],
            "updated_profile": updated,
            "uncertainty_preserved": False,
            "validation_error": err,
            "summary": f"Applicable recommendation: {winner.get('action')} ({winner.get('source_ref')}).",
        }

    return {
        "applicable": applicable,
        "indeterminate": indeterminate,
        "updated_profile": updated,
        "uncertainty_preserved": True,
        "validation_error": err,
        "summary": "Uncertainty preserved: multiple, zero, or indeterminate recommendations remain after clarification.",
    }


def continue_after_clarification(
    session_state: ClarificationSessionState,
    user_answer: Any,
    use_llm: bool = True,
) -> dict[str, Any]:
    """Connected multi-turn answer handler: validate -> update -> re-evaluate -> follow up or conclude."""
    if not session_state.current_factor:
        return {
            "resolved": False,
            "uncertainty_preserved": True,
            "summary": "No pending clarification factor in session state.",
            "follow_up_question": None,
            "session_state": session_state.model_dump(),
            "citations": session_state.citations,
        }

    fkey = session_state.current_factor
    re_out = re_evaluate_after_answer(
        session_state.competing_recs,
        session_state.profile,
        fkey,
        user_answer,
        conflict_type=session_state.disagreement_type or "Applicability difference",
    )

    if re_out["validation_error"]:
        session_state.history.append({
            "factor": fkey,
            "answer": user_answer,
            "validation_error": re_out["validation_error"],
        })
        return {
            "resolved": False,
            "applicable": re_out["applicable"],
            "indeterminate": re_out["indeterminate"],
            "uncertainty_preserved": True,
            "validation_error": re_out["validation_error"],
            "summary": "The answer was not accepted; please answer the same clarification again.",
            "follow_up_question": session_state.pending_question or verbalize_question(
                fkey,
                "",
                session_state.query,
                affected_actions=[rec.get("action", "") for rec, _ in session_state.competing_recs],
                use_llm=use_llm,
                conditions=[
                    condition
                    for _, conditions in session_state.competing_recs
                    for condition in conditions
                ],
            ),
            "next_factor": fkey,
            "citations": session_state.citations,
            "session_state": session_state.model_dump(),
        }

    session_state.profile = re_out["updated_profile"]
    if fkey not in session_state.asked_factors:
        session_state.asked_factors.append(fkey)
    session_state.history.append({"factor": fkey, "answer": user_answer, "validation_error": re_out["validation_error"]})

    # If unresolved and indeterminate recs remain within turn budget, check next highest-IG factor
    follow_up_q: Optional[str] = None
    next_factor: Optional[str] = None
    if (
        re_out["uncertainty_preserved"]
        and re_out["indeterminate"]
        and len(session_state.asked_factors) < session_state.max_turns
        and session_state.disagreement_type not in {"Genuine disagreement", "ABSTAIN"}
    ):
        all_conds = [c for _, conds in session_state.competing_recs for c in conds]
        next_dec = select_decisive_factor(
            session_state.competing_recs,
            all_conds,
            session_state.profile,
            excluded_factors=set(session_state.asked_factors),
        )
        if next_dec.is_decisive and next_dec.selected_factor:
            next_factor = next_dec.selected_factor
            follow_up_q = verbalize_question(
                next_factor,
                next_dec.threshold_hint,
                session_state.query,
                affected_actions=[r.get("action", "") for r, _ in session_state.competing_recs],
                why_needed=next_dec.why_needed,
                use_llm=use_llm,
                conditions=all_conds,
            )

    session_state.current_factor = next_factor
    session_state.pending_question = follow_up_q
    return {
        "resolved": not re_out["uncertainty_preserved"],
        "applicable": re_out["applicable"],
        "indeterminate": re_out["indeterminate"],
        "uncertainty_preserved": re_out["uncertainty_preserved"],
        "validation_error": re_out["validation_error"],
        "summary": re_out["summary"],
        "follow_up_question": follow_up_q,
        "next_factor": next_factor,
        "citations": session_state.citations,
        "session_state": session_state.model_dump(),
    }


def _is_patient_specific_query(query: str, target_guidelines: Optional[list[str]] = None) -> bool:
    """Distinguish patient-situated decision queries from explicit single-guideline rule lookups."""
    if re.search(
        r"^(according to|what\s+is\s+the\s+(?:target|upper|sodium)|what\s+does\s+|in\s+[\w.-]+(?:\s+[\w.-]+){0,3},?\s+what\b)",
        query.strip(),
        re.I,
    ):
        return False
    return bool(
        re.search(
            r"\b(a patient|an adult|a woman|a man|should\s+(?:this|the|an|a)|can\s+they|be\s+(?:started|initiated)|right\s+now)\b",
            query,
            re.I,
        )
    )


def _score_conflict_relevance(
    query: str,
    primary: dict[str, Any],
    comp: dict[str, Any],
    hit_sim_map: Optional[dict[str, float]] = None,
    hit_rank_map: Optional[dict[str, int]] = None,
) -> tuple[int, float, float, int]:
    """Order pairs by shared intervention, lexical alignment, similarity, then retrieval rank."""
    generic_terms = {
        "about", "according", "apply", "based", "does", "guideline",
        "guidelines", "patient", "patients", "recommendation",
        "recommendations", "should", "what", "whether",
    }
    q_toks = {
        token for token in re.findall(r"[a-z0-9]+", query.lower())
        if len(token) >= 3 and token not in generic_terms
    }
    r1 = primary.get("r", {})
    r2 = comp.get("r2", {})
    intervention1 = primary.get("i") or {}
    intervention2 = comp.get("i2") or {}
    i1 = intervention1.get("intervention_id") or r1.get("intervention_id") or ""
    i2 = intervention2.get("intervention_id") or r2.get("intervention_id") or ""
    p1_id = (primary.get("p") or {}).get("passage_id", "")
    p2_id = (comp.get("p2") or {}).get("passage_id", "")
    p1_txt = (primary.get("p") or {}).get("verbatim_text", "")
    p2_txt = (comp.get("p2") or {}).get("verbatim_text", "")

    cand_txt = (
        f"{r1.get('action', '')} {r2.get('action', '')} "
        f"{intervention1.get('canonical_name', '')} {intervention2.get('canonical_name', '')} "
        f"{p1_txt[:350]} {p2_txt[:350]}"
    ).lower()
    cand_toks = set(re.findall(r"[a-z0-9]+", cand_txt))
    lexical_alignment = len(q_toks & cand_toks) / len(q_toks) if q_toks else 0.0

    parent1 = intervention1.get("parent_intervention_id") or i1
    parent2 = intervention2.get("parent_intervention_id") or i2
    shared_intervention = int(bool(parent1 and parent1 == parent2))
    pair_similarity = (
        (hit_sim_map or {}).get(p1_id, 0.0) + (hit_sim_map or {}).get(p2_id, 0.0)
    ) / 2
    retrieval_rank = -sum(
        (hit_rank_map or {}).get(passage_id, len(hit_rank_map or {}))
        for passage_id in (p1_id, p2_id)
    )
    return shared_intervention, lexical_alignment, pair_similarity, retrieval_rank


def load_local_bundle(path: Path = BUNDLE_PATH) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def run_b5_live(
    query: str,
    profile: Optional[PatientProfile] = None,
    top_k: int = 8,
    use_llm: bool = True,
    use_cache: bool = True,
) -> dict[str, Any]:
    """Live B5 pipeline: query -> ChromaDB -> Neo4j -> Conflict/Single-Rec Check -> IG f* -> LLM -> SessionState."""
    if profile is None:
        profile = parse_patient_profile_from_query(query)

    ctx = retrieve_hybrid_context(query, top_k=top_k, use_cache=use_cache)
    pipeline_diagnostics = dict(ctx.get("diagnostics") or {})
    if ctx["abstain"]:
        pipeline_diagnostics["route"] = "retrieval_abstain"
        return {
            "abstained": True,
            "best_similarity": ctx["best_similarity"],
            "answer": "ABSTAIN: Insufficient evidence-grounded support in the ingested CKD guidelines.",
            "disagreement_type": "ABSTAIN",
            "clarification_question": None,
            "selected_factor": None,
            "threshold_hint": "",
            "decision_sensitivity_score": 0.0,
            "differentiating_factors": [],
            "competing_recs": [],
            "citations": [],
            "uncertainty_preserved": True,
            "is_decisive": False,
            "session_state": None,
            "pipeline_diagnostics": pipeline_diagnostics,
        }

    subgraph = ctx["subgraph"]
    recs = subgraph.get("recommendations", [])
    conflicts = subgraph.get("conflicts", [])
    target_guidelines = ctx.get("target_guidelines", [])
    hits = ctx["hits"]
    selection_diagnostics: dict[str, Any] = {
        "recommendation_rows": len(recs),
        "conflict_rows": len(conflicts),
        "target_guidelines": target_guidelines,
    }
    pipeline_diagnostics["conflict_selection"] = selection_diagnostics

    citations: list[dict[str, Any]] = []
    seen_cites: set[tuple[str, int]] = set()
    for h in hits[:5]:
        key = (h["guideline_id"], h["page_number"])
        if key not in seen_cites:
            seen_cites.add(key)
            citations.append(
                {
                    "guideline_id": h["guideline_id"],
                    "page_number": h["page_number"],
                    "section": h["section"],
                    "passage_id": h["passage_id"],
                    "source_ref": h["source_ref"],
                    "quote": h["text"][:350],
                }
            )

    is_single_guideline_query = len(target_guidelines) == 1 and not re.search(
        r"\b(compare\s+guidelines?|disagree|conflict)\b", query, re.I
    )

    filtered_conflicts = conflicts
    if target_guidelines and len(target_guidelines) > 1:
        tg_set = set(target_guidelines)
        scoped = [c for c in conflicts if c.get("g2", {}).get("guideline_id") in tg_set]
        selection_diagnostics["target_scoped_conflict_rows"] = len(scoped)
        if scoped:
            filtered_conflicts = scoped
    selection_diagnostics["eligible_conflict_rows"] = len(filtered_conflicts)

    # Branch 1: Competing recommendations found via CONTRADICTS / SUPERSEDES
    hit_sim_map = {h["passage_id"]: float(h.get("similarity", 0.0)) for h in hits}
    hit_rank_map = {h["passage_id"]: idx for idx, h in enumerate(hits)}
    recs_ranked = sorted(
        recs,
        key=lambda r: hit_sim_map.get((r.get("p") or {}).get("passage_id", ""), 0.0),
        reverse=True,
    )

    best_comp = None
    best_primary = None
    if not recs_ranked:
        selection_diagnostics["reason"] = "no_recommendations_linked_to_retrieved_passages"
    elif is_single_guideline_query:
        selection_diagnostics["reason"] = "single_guideline_query_uses_applicability_route"
    elif not filtered_conflicts:
        selection_diagnostics["reason"] = "no_conflict_edges_for_retrieved_recommendations"
    if recs_ranked and filtered_conflicts and not is_single_guideline_query:
        recs_by_id: dict[str, dict[str, Any]] = {}
        for rec in recs_ranked:
            rec_id = rec.get("r", {}).get("rec_id")
            if rec_id and rec_id not in recs_by_id:
                recs_by_id[rec_id] = rec
        valid_conflicts = [
            conflict for conflict in filtered_conflicts
            if conflict.get("source_rec_id") in recs_by_id and conflict.get("r2")
        ]
        selection_diagnostics["valid_conflict_endpoint_rows"] = len(valid_conflicts)
        retrieved_conflicts = [
            conflict
            for conflict in valid_conflicts
            if (
                (recs_by_id[conflict["source_rec_id"]].get("p") or {}).get("passage_id")
                in hit_rank_map
                or (conflict.get("p2") or {}).get("passage_id") in hit_rank_map
            )
        ]
        selection_diagnostics["retrieved_supported_conflict_rows"] = len(retrieved_conflicts)
        ranked_conflicts = sorted(
            retrieved_conflicts,
            key=lambda c: _score_conflict_relevance(
                query,
                recs_by_id[c["source_rec_id"]],
                c,
                hit_sim_map=hit_sim_map,
                hit_rank_map=hit_rank_map,
            ),
            reverse=True,
        )
        cand_comp = ranked_conflicts[0] if ranked_conflicts else None
        cand_primary = recs_by_id[cand_comp["source_rec_id"]] if cand_comp else None
        if cand_comp is not None and cand_primary is not None:
            best_comp = cand_comp
            best_primary = cand_primary
            selection_diagnostics["reason"] = "conflict_pair_selected"
        elif not valid_conflicts:
            selection_diagnostics["reason"] = "conflict_endpoints_not_linked_to_retrieved_recommendations"
        elif not retrieved_conflicts:
            selection_diagnostics["reason"] = "no_conflict_pair_supported_by_retrieved_passages"
        else:
            selection_diagnostics["reason"] = "no_ranked_conflict_pair"

    if best_comp is not None and best_primary is not None:
        comp = best_comp
        primary = best_primary

        rec_a = dict(primary["r"])
        rec_a["passage_id"] = primary["p"]["passage_id"] if primary.get("p") else rec_a.get("passage_id", "")
        rec_a["intervention_id"] = (primary.get("i") or {}).get("intervention_id") or rec_a.get("intervention_id")
        rec_a["intervention_name"] = (primary.get("i") or {}).get("canonical_name", "")
        conds_a = primary.get("conditions", [])
        guid_a = dict(primary["g"]) if primary.get("g") else {}
        ev_a = dict(primary["e"]) if primary.get("e") else None

        rec_b = dict(comp["r2"])
        rec_b["passage_id"] = comp["p2"]["passage_id"] if comp.get("p2") else rec_b.get("passage_id", "")
        rec_b["intervention_id"] = (comp.get("i2") or {}).get("intervention_id") or rec_b.get("intervention_id")
        rec_b["intervention_name"] = (comp.get("i2") or {}).get("canonical_name", "")
        conds_b = comp.get("conditions", [])
        guid_b = dict(comp["g2"]) if comp.get("g2") else {}
        ev_b = dict(comp["e2"]) if comp.get("e2") else None

        for label_rec, label_p in [(rec_a, primary.get("p")), (rec_b, comp.get("p2"))]:
            if label_p:
                k = (label_rec.get("guideline_id", ""), int(label_p.get("page_number", 0)))
                if k not in seen_cites:
                    seen_cites.add(k)
                    citations.append(
                        {
                            "guideline_id": k[0],
                            "page_number": k[1],
                            "section": label_p.get("section", ""),
                            "passage_id": label_p.get("passage_id", ""),
                            "source_ref": label_p.get("source_ref", ""),
                            "quote": label_p.get("verbatim_text", "")[:350],
                        }
                    )

        conflict = classify_disagreement(
            rec_a, conds_a, guid_a, ev_a,
            rec_b, conds_b, guid_b, ev_b,
            supersedes_edge=(comp.get("rel_type") == "SUPERSEDES"),
        )
        pipeline_diagnostics["route"] = "conflict_pair"
        pipeline_diagnostics["classification"] = {
            "disagreement_type": conflict.disagreement_type,
            "abstain_reason": conflict.abstain_reason,
            "differentiating_condition_count": len(conflict.differentiating_conditions),
        }
        selection_diagnostics["selected_recommendation_ids"] = [
            str(rec.get("rec_id") or "") for rec in (rec_a, rec_b)
        ]

        active_pairs: list[tuple[dict[str, Any], list[dict[str, Any]]]] = [(rec_a, conds_a), (rec_b, conds_b)]
        if conflict.disagreement_type == "Temporal difference":
            newer_rec_id = comp.get("supersedes_newer_rec_id")
            temporal_pair = {
                rec_a.get("rec_id"): (rec_a, conds_a),
                rec_b.get("rec_id"): (rec_b, conds_b),
            }
            if newer_rec_id in temporal_pair:
                active_pairs = [temporal_pair[newer_rec_id]]
                rec_new, _ = active_pairs[0]
                conflict.explanation = (
                    f"Using the recommendation identified as newer by the explicit SUPERSEDES edge: "
                    f"{rec_new.get('action')} ({rec_new.get('source_ref')})."
                )
            decision = ClarificationDecision(is_decisive=False)
        elif conflict.disagreement_type in {
            "No conflict",
            "Context difference",
            "Evidence difference",
            "Genuine disagreement",
            "ABSTAIN",
        }:
            decision = ClarificationDecision(is_decisive=False)
        else:
            decision = select_decisive_factor(active_pairs, conflict.differentiating_conditions, profile)
            # If differentiating conditions didn't isolate a single flip, inspect all KG conditions attached
            # to any still-INDETERMINATE recommendation in the active pair.
            if not decision.is_decisive and any(
                evaluate_recommendation(cs, profile) == "INDETERMINATE" for _, cs in active_pairs
            ):
                decision = select_decisive_factor(active_pairs, conds_a + conds_b, profile)

        active_conditions = [condition for _, conditions in active_pairs for condition in conditions]
        applicability_statuses = [
            (recommendation, evaluate_recommendation(conditions, profile))
            for recommendation, conditions in active_pairs
        ]
        applicable_recs = [recommendation for recommendation, status in applicability_statuses if status == "APPLICABLE"]
        indeterminate_recs = [recommendation for recommendation, status in applicability_statuses if status == "INDETERMINATE"]
        resolved_recommendation = (
            applicable_recs[0]
            if len(applicable_recs) == 1 and not indeterminate_recs
            else None
        )
        if resolved_recommendation and conflict.disagreement_type != "ABSTAIN":
            conflict.explanation = (
                f"Applicable recommendation: {resolved_recommendation.get('action')} "
                f"({resolved_recommendation.get('source_ref')})."
            )
        elif conflict.disagreement_type == "ABSTAIN":
            pipeline_diagnostics["classification"]["applicability_winner_suppressed"] = bool(
                resolved_recommendation
            )
        missing_factors = sorted(
            {
                (condition.get("factor_id") or condition.get("attribute") or "").lower().replace("factor_", "")
                for condition in conflict.differentiating_conditions
                if (condition.get("factor_id") or condition.get("attribute"))
                and condition.get("role") != "context"
                and is_patient_fact_condition(condition)
                and profile.state_of(
                    (condition.get("factor_id") or condition.get("attribute") or "").lower().replace("factor_", "")
                ) in (PatientStateValue.UNKNOWN, PatientStateValue.CONFLICTING)
            }
            | set(decision.candidate_scores)
        )
        q = (
            verbalize_question(
                decision.selected_factor,
                decision.threshold_hint,
                query,
                affected_actions=[r.get("action", "") for r, _ in active_pairs],
                why_needed=decision.why_needed,
                use_llm=use_llm,
                conditions=active_conditions,
            )
            if decision.is_decisive and decision.selected_factor
            else None
        )

        session = ClarificationSessionState(
            query=query,
            profile=profile,
            competing_recs=active_pairs,
            disagreement_type=conflict.disagreement_type,
            current_factor=decision.selected_factor,
            citations=citations,
            pending_question=q,
        )
        return {
            "abstained": conflict.disagreement_type == "ABSTAIN",
            "best_similarity": ctx["best_similarity"],
            "answer": (
                "ABSTAIN: " + conflict.explanation
                if conflict.disagreement_type == "ABSTAIN"
                else conflict.explanation
            ),
            "disagreement_type": conflict.disagreement_type,
            "clarification_question": q,
            "selected_factor": decision.selected_factor,
            "threshold_hint": decision.threshold_hint,
            "decision_sensitivity_score": decision.decision_sensitivity_score,
            "differentiating_factors": conflict.differentiating_factors,
            "missing_factors": missing_factors,
            "competing_recs": active_pairs,
            "citations": citations,
            "uncertainty_preserved": (
                conflict.disagreement_type != "No conflict"
                and (
                    conflict.disagreement_type == "Genuine disagreement"
                    or conflict.disagreement_type == "ABSTAIN"
                    or bool(indeterminate_recs)
                    or (len(applicable_recs) != 1 and not resolved_recommendation)
                )
            ),
            "is_decisive": decision.is_decisive,
            "session_state": session.model_dump(),
            "conflict_record": conflict.model_dump(),
            "pipeline_diagnostics": pipeline_diagnostics,
        }

    # Branch 2 (Problem 3 fix): Single-recommendation applicability check before direct synthesis
    if recs_ranked and _is_patient_specific_query(query, target_guidelines):
        primary = recs_ranked[0]
        rec_a = dict(primary["r"])
        rec_a["passage_id"] = (primary.get("p") or {}).get("passage_id", rec_a.get("passage_id", ""))
        rec_a["source_ref"] = (primary.get("p") or {}).get("source_ref", rec_a.get("source_ref", ""))
        rec_a["intervention_id"] = (primary.get("i") or {}).get("intervention_id") or rec_a.get("intervention_id")
        conds_a = primary.get("conditions", [])
        unsupported_conditions = [
            condition for condition in conds_a
            if condition.get("role") != "context" and not _condition_has_source_support(condition)
        ]
        if unsupported_conditions:
            pipeline_diagnostics["route"] = "single_recommendation"
            pipeline_diagnostics["classification"] = {
                "disagreement_type": "ABSTAIN",
                "abstain_reason": "condition_source_support_unverified",
                "unsupported_condition_count": len(unsupported_conditions),
            }
            return {
                "abstained": True,
                "best_similarity": ctx["best_similarity"],
                "answer": "ABSTAIN: The recommendation's applicability conditions could not be verified against their source passages.",
                "disagreement_type": "ABSTAIN",
                "clarification_question": None,
                "selected_factor": None,
                "threshold_hint": "",
                "decision_sensitivity_score": 0.0,
                "differentiating_factors": [],
                "missing_factors": [],
                "competing_recs": [(rec_a, conds_a)],
                "citations": citations,
                "uncertainty_preserved": True,
                "is_decisive": False,
                "session_state": None,
                "conflict_record": {
                    "recommendation_ids": [str(rec_a.get("rec_id", ""))],
                    "condition_ids": [
                        str(condition.get("cond_id", ""))
                        for condition in unsupported_conditions
                    ],
                    "guideline_versions": {
                        str(rec_a.get("guideline_id", "")): str(rec_a.get("version", ""))
                    },
                    "passage_ids": [
                        str(condition.get("passage_id", ""))
                        for condition in unsupported_conditions
                    ],
                    "source_refs": [
                        str(condition.get("source_ref", ""))
                        for condition in unsupported_conditions
                    ],
                },
                "pipeline_diagnostics": pipeline_diagnostics,
            }
        if conds_a and evaluate_recommendation(conds_a, profile) == "INDETERMINATE":
            pipeline_diagnostics["route"] = "single_recommendation"
            selection_diagnostics["reason"] = "missing_factor_requires_clarification"
            decision = select_decisive_factor([(rec_a, conds_a)], conds_a, profile)
            if decision.is_decisive and decision.selected_factor:
                q = verbalize_question(
                    decision.selected_factor,
                    decision.threshold_hint,
                    query,
                    affected_actions=[rec_a.get("action", "")],
                    why_needed=decision.why_needed,
                    use_llm=use_llm,
                    conditions=conds_a,
                )
                session = ClarificationSessionState(
                    query=query,
                    profile=profile,
                    competing_recs=[(rec_a, conds_a)],
                    disagreement_type="Single-recommendation applicability",
                    current_factor=decision.selected_factor,
                    citations=citations,
                )
                return {
                    "abstained": False,
                    "best_similarity": ctx["best_similarity"],
                    "answer": f"Applicability of {rec_a.get('action')} ({rec_a.get('source_ref')}) depends on missing patient factor: {decision.selected_factor}.",
                    "disagreement_type": None,
                    "clarification_question": q,
                    "selected_factor": decision.selected_factor,
                    "threshold_hint": decision.threshold_hint,
                    "decision_sensitivity_score": decision.decision_sensitivity_score,
                    "differentiating_factors": [decision.selected_factor],
                    "missing_factors": [decision.selected_factor],
                    "competing_recs": [(rec_a, conds_a)],
                    "citations": citations,
                    "uncertainty_preserved": True,
                    "is_decisive": True,
                    "session_state": session.model_dump(),
                    "pipeline_diagnostics": pipeline_diagnostics,
                }
        pipeline_diagnostics["route"] = "single_recommendation"
        selection_diagnostics["reason"] = "applicability_determinate_or_no_decisive_factor"

    # Branch 3: Direct grounded answer (determinate or general rule lookup)
    if "route" not in pipeline_diagnostics:
        pipeline_diagnostics["route"] = "direct_answer"
    if "reason" not in selection_diagnostics:
        selection_diagnostics["reason"] = "no_patient_specific_recommendation_route_taken"
    context_text = "\n\n".join(f"[{h['source_ref']}] {h['text'][:500]}" for h in hits[:3])
    answer = None
    if use_llm:
        prompt = (
            "Answer the clinical guideline question strictly using ONLY the provided guideline passages. "
            "Cite the guideline and page number. Do not invent thresholds.\n\n"
            f"Question: {query}\n\nPassages:\n{context_text}\n\nAnswer:"
        )
        answer = cached_llm_call(prompt, system_tag="b5_direct_answer", max_tokens=260)
    if not answer:
        answer = f"Based on retrieved guideline evidence ({hits[0]['source_ref']}): {hits[0]['text'][:320]}"

    return {
        "abstained": False,
        "best_similarity": ctx["best_similarity"],
        "answer": answer,
        "disagreement_type": None,
        "clarification_question": None,
        "selected_factor": None,
        "threshold_hint": "",
        "decision_sensitivity_score": 0.0,
        "differentiating_factors": [],
        "competing_recs": [],
        "citations": citations,
        "uncertainty_preserved": False,
        "is_decisive": False,
        "session_state": None,
        "pipeline_diagnostics": pipeline_diagnostics,
    }


def parse_patient_profile_from_query(query: str) -> PatientProfile:
    """Extract known patient facts ONLY from the user's raw query text (no benchmark leakage)."""
    known: dict[str, Any] = {}
    conds, _, _ = extract_conditions_from_text(
        text=query,
        rec_id="QUERY",
        passage_id="QUERY_P",
        sentence_ids=[],
        page_number=1,
        source_ref="query",
    )
    for c in conds:
        fkey = _canonical_factor(c.factor_id or c.attribute)
        known[fkey] = normalize_boolean_value(c.value) or c.value

    m_egfr = re.search(r"\beGFR\s*(?:of|is|=)?\s*(\d+(?:\.\d+)?)\b", query, re.I)
    if m_egfr:
        known["egfr"] = float(m_egfr.group(1))
    m_uacr = re.search(r"\b(?:u?ACR|albuminuria)\s*(?:of|is|=)?\s*(\d+(?:\.\d+)?)\s*(mg/g|mg/mmol)?", query, re.I)
    if m_uacr:
        val = float(m_uacr.group(1))
        if m_uacr.group(2) and "mg/g" in m_uacr.group(2).lower():
            val = round(val / 8.84, 1)
        known["uacr"] = val
    m_k = re.search(r"\bpotassium\s*(?:of|is|=)?\s*(\d+(?:\.\d+)?)\b", query, re.I)
    if m_k:
        known["serum_potassium"] = float(m_k.group(1))
    if re.search(r"\b(no|without|denies)\s+(?:type\s*2\s*)?diabetes\b|\bno\s+T2D\b", query, re.I):
        known["diabetes_type"] = "none"
    elif re.search(r"\b(T2D|type\s*2\s*diabetes)\b", query, re.I):
        known["diabetes_type"] = "T2D"
    if re.search(r"\bhypertension\b", query, re.I) and not re.search(
        r"\b(no|without|denies|absent)\s+(?:history\s+of\s+)?hypertension\b",
        query,
        re.I,
    ):
        known["hypertension"] = "true"

    return PatientProfile(known=known)


def _derive_kg_post_clarification_outcomes(
    session_state: ClarificationSessionState,
    factor: str,
) -> dict[str, dict[str, str]]:
    conditions = [
        condition
        for _, rec_conditions in session_state.competing_recs
        for condition in rec_conditions
    ]
    probes = generate_factor_probes(factor, conditions)
    outcomes: dict[str, dict[str, str]] = {}
    for answer in probes:
        updated_profile = session_state.profile.with_update(factor, answer)
        outcome_key = f"{factor}={answer:g}" if isinstance(answer, float) else f"{factor}={answer}"
        outcomes[outcome_key] = {
            str(recommendation.get("rec_id", f"recommendation_{index + 1}")):
                evaluate_recommendation(rec_conditions, updated_profile)
            for index, (recommendation, rec_conditions) in enumerate(session_state.competing_recs)
        }
    return outcomes


def run_b5_live_query(
    query: str,
    use_llm: bool = True,
    use_cache: bool = True,
) -> SystemPrediction:
    """Run B5 from query text only; the evaluation harness assigns the case ID afterward."""
    out = run_b5_live(query, profile=None, top_k=8, use_llm=use_llm, use_cache=use_cache)
    cits = [
        CitationRef(
            guideline_id=c["guideline_id"],
            page_number=c.get("page_number"),
            section=c.get("section", ""),
            passage_id=c.get("passage_id", ""),
        )
        for c in out.get("citations", [])
    ]
    qs = [out["clarification_question"]] if out.get("clarification_question") else []
    sel_factor = out.get("selected_factor")
    post_outcomes: dict[str, dict[str, str]] = {}
    if qs and out.get("session_state") and sel_factor:
        session = ClarificationSessionState(**out["session_state"])
        post_outcomes = _derive_kg_post_clarification_outcomes(session, sel_factor)

    return SystemPrediction(
        case_id="",
        system_name="B5_live",
        predicted_answer=out["answer"],
        predicted_disagreement_type=out.get("disagreement_type"),
        predicted_missing_factors=out.get("missing_factors", out.get("differentiating_factors", [])),
        selected_factor=sel_factor,
        clarification_questions=qs,
        post_clarification_outcomes=post_outcomes,
        conflict_record=out.get("conflict_record", {}),
        pipeline_diagnostics=out.get("pipeline_diagnostics", {}),
        citations=cits,
        abstained=out.get("abstained", False),
        uncertainty_preserved=out.get("uncertainty_preserved", False),
        decision_sensitivity_score=float(out.get("decision_sensitivity_score", 0.0)),
    )
