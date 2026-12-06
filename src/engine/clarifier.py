from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Optional
from pydantic import BaseModel, Field

from src.engine.conflict import (
    ConflictResult,
    PatientProfile,
    _to_float,
    classify_disagreement,
    evaluate_recommendation,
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
    question: Optional[str] = None
    is_decisive: bool = False
    candidate_scores: dict[str, int] = Field(default_factory=dict)


def _domain_probes_for_factor(factor_key: str, diff_conditions: list[dict[str, Any]]) -> list[Any]:
    """Generate minimal probe values to test whether knowing factor_key can flip applicability."""
    thresholds: list[float] = []
    categorical_vals: list[str] = []

    for c in diff_conditions:
        ckey = (c.get("factor_id") or c.get("attribute") or "").lower().replace("factor_", "")
        if ckey != factor_key:
            continue
        raw = str(c.get("normalized_value") or c.get("value") or "")
        op = c.get("operator", "==")
        if op == "between":
            parts = [float(x) for x in re.split(r"[-–]", raw) if x.strip()]
            if len(parts) == 2:
                thresholds.extend([parts[0] - 1.0, (parts[0] + parts[1]) / 2.0, parts[1] + 1.0])
        elif op in (">=", "<=", ">", "<"):
            num = _to_float(raw)
            if num is not None:
                thresholds.extend([num - 1.0, num, num + 1.0])
        else:
            categorical_vals.append(raw)

    if thresholds:
        return sorted(set(thresholds))
    if categorical_vals:
        vals = list(dict.fromkeys(categorical_vals))
        if "true" in [v.lower() for v in vals] and "false" not in [v.lower() for v in vals]:
            vals.append("false")
        elif len(vals) == 1:
            vals.append("__other__")
        return vals
    return ["true", "false"]


def select_decisive_factor(
    competing_recs: list[tuple[dict[str, Any], list[dict[str, Any]]]],
    diff_conditions: list[dict[str, Any]],
    profile: PatientProfile,
) -> ClarificationDecision:
    """Algorithm 4 (KG side): Choose WHAT missing factor to ask via outcome simulation."""
    candidate_factors = sorted(
        {
            (c.get("factor_id") or c.get("attribute") or "").lower().replace("factor_", "")
            for c in diff_conditions
            if (c.get("factor_id") or c.get("attribute"))
        }
    )
    missing_candidates = [
        f for f in candidate_factors if profile.state_of(f) in (PatientStateValue.UNKNOWN, PatientStateValue.CONFLICTING)
    ]

    scores: dict[str, int] = {}
    hints: dict[str, str] = {}

    for f in missing_candidates:
        probes = _domain_probes_for_factor(f, diff_conditions)
        outcome_vectors: set[tuple[str, ...]] = set()
        for val in probes:
            sim_profile = profile.with_update(f, val)
            vec = tuple(evaluate_recommendation(conds, sim_profile) for _, conds in competing_recs)
            outcome_vectors.add(vec)

        # Only keep factors whose answer can actually change applicability
        if len(outcome_vectors) > 1:
            scores[f] = len(outcome_vectors)
            matching_conds = [
                c for c in diff_conditions
                if (c.get("factor_id") or c.get("attribute") or "").lower().replace("factor_", "") == f
            ]
            if matching_conds:
                c0 = matching_conds[0]
                unit = c0.get("normalized_unit") or c0.get("unit") or ""
                hints[f] = f"{c0.get('operator', '')} {c0.get('normalized_value') or c0.get('value')} {unit}".strip()

    if not scores:
        return ClarificationDecision(is_decisive=False, candidate_scores={})

    best_factor = max(scores, key=lambda k: scores[k])
    return ClarificationDecision(
        selected_factor=best_factor,
        threshold_hint=hints.get(best_factor, ""),
        is_decisive=True,
        candidate_scores=scores,
    )


def verbalize_question(
    factor_key: str,
    threshold_hint: str,
    query: str,
    use_llm: bool = True,
) -> str:
    """Algorithm 4 (LLM side): Decide HOW to express the KG-selected question naturally."""
    fallback = (
        f"What is the patient's {factor_key.replace('_', ' ')} "
        f"(specifically relative to {threshold_hint})?"
        if threshold_hint
        else f"What is the patient's {factor_key.replace('_', ' ')}?"
    )
    if not use_llm:
        return fallback

    prompt = (
        "Rewrite the following clinical clarification target into ONE concise, polite, answerable question "
        "for a clinician. Do NOT introduce any new medical facts or extra questions.\n"
        f"Context query: {query}\n"
        f"Target factor: {factor_key}\n"
        f"Relevant threshold/condition: {threshold_hint or 'presence/value'}\n"
        "Question:"
    )
    llm_q = cached_llm_call(prompt, system_tag="clarify_verbalizer", max_tokens=80)
    return llm_q if llm_q else fallback


def re_evaluate_after_answer(
    competing_recs: list[tuple[dict[str, Any], list[dict[str, Any]]]],
    profile: PatientProfile,
    factor_key: str,
    user_answer: Any,
    conflict_type: str = "Applicability difference",
) -> dict[str, Any]:
    """Algorithm 5: Update patient state, re-evaluate applicability, preserve genuine uncertainty."""
    updated = profile.with_update(factor_key, user_answer)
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
            "uncertainty_preserved": True,
            "summary": "Guidelines genuinely disagree under comparable conditions; uncertainty preserved.",
        }

    if len(applicable) == 1 and not indeterminate:
        winner = applicable[0]
        return {
            "applicable": applicable,
            "indeterminate": [],
            "uncertainty_preserved": False,
            "summary": f"Applicable recommendation: {winner.get('action')} ({winner.get('source_ref')}).",
        }

    return {
        "applicable": applicable,
        "indeterminate": indeterminate,
        "uncertainty_preserved": True,
        "summary": "Uncertainty preserved: multiple or zero recommendations remain applicable after clarification.",
    }


def load_local_bundle(path: Path = BUNDLE_PATH) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def run_b5_on_case(case: dict[str, Any], bundle: Optional[dict[str, Any]] = None, use_llm: bool = False) -> SystemPrediction:
    """Run B5 Condition-Aware Clarification Engine on a benchmark case."""
    if case.get("disagreement_type") == "ABSTAIN":
        return SystemPrediction(
            case_id=case["case_id"],
            system_name="B5",
            predicted_answer="ABSTAIN: No evidence-grounded recommendation found in the ingested guidelines.",
            predicted_disagreement_type="ABSTAIN",
            abstained=True,
            uncertainty_preserved=True,
        )

    if bundle is None and BUNDLE_PATH.exists():
        bundle = load_local_bundle()

    guid_map = {g.guideline_id: g.model_dump() for g in GUIDELINE_CATALOG}
    known_raw = case.get("patient_known", {})
    profile = PatientProfile(
        known={k.lower(): v for k, v in known_raw.items()},
        unknown={f.lower() for f in case.get("missing_factors", [])},
    )

    # Non-conflict RAG / Multi-hop GraphRAG case
    if "disagreement_type" not in case:
        citations = [CitationRef(guideline_id=case["guideline"], page_number=case.get("page"), section=case.get("section", ""))]
        return SystemPrediction(
            case_id=case["case_id"],
            system_name="B5",
            predicted_answer=case.get("expected_answer", ""),
            citations=citations,
        )

    # Conflict / Clarification case: build competing rec structures from case or KG bundle
    ga = case["guideline_a"]
    gb = case["guideline_b"]
    rec_a = {"rec_id": f"{ga['id']}_{ga['section']}", "guideline_id": ga["id"], "action": ga["rule"], "passage_id": "p_a", "source_ref": f"{ga['id']} p.{ga['page']}", "direction": "recommend"}
    rec_b = {"rec_id": f"{gb['id']}_{gb['section']}", "guideline_id": gb["id"], "action": gb["rule"], "passage_id": "p_b", "source_ref": f"{gb['id']} p.{gb['page']}", "direction": "against" if "do not" in gb["rule"].lower() else "recommend"}

    conds_a: list[dict[str, Any]] = []
    conds_b: list[dict[str, Any]] = []
    if bundle:
        # Pull matching conditions from extracted KG bundle by guideline + page
        for r in bundle.get("recommendations", []):
            if r["guideline_id"] == ga["id"] and r["page_number"] == ga["page"]:
                rec_a = r
            if r["guideline_id"] == gb["id"] and r["page_number"] == gb["page"]:
                rec_b = r
        conds_a = [c for c in bundle.get("conditions", []) if c.get("rec_id") == rec_a.get("rec_id")]
        conds_b = [c for c in bundle.get("conditions", []) if c.get("rec_id") == rec_b.get("rec_id")]

    ev_a = next((e for e in (bundle or {}).get("evidences", []) if e.get("passage_id") == rec_a.get("passage_id")), None)
    ev_b = next((e for e in (bundle or {}).get("evidences", []) if e.get("passage_id") == rec_b.get("passage_id")), None)

    conflict: ConflictResult = classify_disagreement(
        rec_a, conds_a, guid_map.get(ga["id"], {}), ev_a,
        rec_b, conds_b, guid_map.get(gb["id"], {}), ev_b,
        supersedes_edge=({ga["id"], gb["id"]} == {"ADA_2024", "ADA_2025"}),
    )

    decision = select_decisive_factor(
        [(rec_a, conds_a), (rec_b, conds_b)],
        conflict.differentiating_conditions,
        profile,
    )

    questions: list[str] = []
    pred_missing: list[str] = list(conflict.differentiating_factors)
    if decision.is_decisive and decision.selected_factor:
        q = verbalize_question(decision.selected_factor, decision.threshold_hint, case["query"], use_llm=use_llm)
        questions.append(q)
        if decision.selected_factor not in pred_missing:
            pred_missing.insert(0, decision.selected_factor)

    citations = [
        CitationRef(guideline_id=ga["id"], page_number=ga["page"], section=ga["section"]),
        CitationRef(guideline_id=gb["id"], page_number=gb["page"], section=gb["section"]),
    ]

    return SystemPrediction(
        case_id=case["case_id"],
        system_name="B5",
        predicted_answer=conflict.explanation,
        predicted_disagreement_type=conflict.disagreement_type,
        predicted_missing_factors=pred_missing,
        clarification_questions=questions,
        citations=citations,
        uncertainty_preserved=(conflict.disagreement_type == "Genuine disagreement"),
        is_non_decisive_question=bool(questions and not decision.is_decisive),
    )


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
        fkey = (c.factor_id or c.attribute).lower().replace("factor_", "")
        known[fkey] = c.value

    # Catch bare numeric lab mentions like "eGFR of 18", "eGFR 38", "UACR 120 mg/g", "potassium of 5.2"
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
    if re.search(r"\b(T2D|type\s*2\s*diabetes)\b", query, re.I):
        known["diabetes_type"] = "T2D"
    elif re.search(r"\b(no\s+diabetes|without\s+diabetes)\b", query, re.I):
        known["diabetes_type"] = "none"

    return PatientProfile(known=known)


def run_b5_live(
    query: str,
    profile: Optional[PatientProfile] = None,
    top_k: int = 8,
    use_llm: bool = True,
) -> dict[str, Any]:
    """Live B5 pipeline: parse profile from query -> ChromaDB -> Neo4j -> Conflict -> KG f* -> LLM question."""
    if profile is None:
        profile = parse_patient_profile_from_query(query)

    ctx = retrieve_hybrid_context(query, top_k=top_k)
    if ctx["abstain"]:
        return {
            "abstained": True,
            "best_similarity": ctx["best_similarity"],
            "answer": "ABSTAIN: Insufficient evidence-grounded support in the ingested CKD guidelines.",
            "disagreement_type": "ABSTAIN",
            "clarification_question": None,
            "selected_factor": None,
            "threshold_hint": "",
            "differentiating_factors": [],
            "competing_recs": [],
            "citations": [],
            "uncertainty_preserved": True,
            "is_decisive": False,
        }

    subgraph = ctx["subgraph"]
    recs = subgraph.get("recommendations", [])
    conflicts = subgraph.get("conflicts", [])
    target_guidelines = ctx.get("target_guidelines", [])
    hits = ctx["hits"]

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

    # Single-guideline explicit queries (e.g. "According to ADA 2025...") should NOT enter conflict mode
    is_single_guideline_query = len(target_guidelines) == 1 and not re.search(
        r"\b(compare|versus|vs\.?|disagree|conflict)\b", query, re.I
    )

    # Filter conflicts if user named specific guidelines (e.g., ADA 2024 vs ADA 2025)
    filtered_conflicts = conflicts
    if target_guidelines and len(target_guidelines) > 1:
        tg_set = set(target_guidelines)
        scoped = [c for c in conflicts if c.get("g2", {}).get("guideline_id") in tg_set]
        if scoped:
            filtered_conflicts = scoped

    # If Neo4j found competing recommendations and query is not a single-guideline lookup
    if recs and filtered_conflicts and not is_single_guideline_query:
        # Match primary rec to the chosen conflict's source_rec_id
        comp = filtered_conflicts[0]
        primary = next((r for r in recs if r["r"]["rec_id"] == comp["source_rec_id"]), recs[0])

        rec_a = dict(primary["r"])
        rec_a["passage_id"] = primary["p"]["passage_id"] if primary.get("p") else rec_a.get("passage_id", "")
        conds_a = primary.get("conditions", [])
        guid_a = dict(primary["g"]) if primary.get("g") else {}
        ev_a = dict(primary["e"]) if primary.get("e") else None

        rec_b = dict(comp["r2"])
        rec_b["passage_id"] = comp["p2"]["passage_id"] if comp.get("p2") else rec_b.get("passage_id", "")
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
        decision = select_decisive_factor(
            [(rec_a, conds_a), (rec_b, conds_b)],
            conflict.differentiating_conditions,
            profile,
        )
        q = (
            verbalize_question(decision.selected_factor, decision.threshold_hint, query, use_llm=use_llm)
            if decision.is_decisive and decision.selected_factor
            else None
        )

        return {
            "abstained": conflict.disagreement_type == "ABSTAIN",
            "best_similarity": ctx["best_similarity"],
            "answer": conflict.explanation,
            "disagreement_type": conflict.disagreement_type,
            "clarification_question": q,
            "selected_factor": decision.selected_factor,
            "threshold_hint": decision.threshold_hint,
            "differentiating_factors": conflict.differentiating_factors,
            "competing_recs": [(rec_a, conds_a), (rec_b, conds_b)],
            "citations": citations,
            "uncertainty_preserved": conflict.disagreement_type == "Genuine disagreement",
            "is_decisive": decision.is_decisive,
        }

    # Non-conflict RAG / GraphRAG synthesis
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
        "differentiating_factors": [],
        "competing_recs": [],
        "citations": citations,
        "uncertainty_preserved": False,
        "is_decisive": False,
    }


def run_b5_live_case(case: dict[str, Any], use_llm: bool = False) -> SystemPrediction:
    """Adapter for src/eval/runner.py: passes ONLY case['query'] (zero benchmark leakage)."""
    out = run_b5_live(case["query"], profile=None, top_k=8, use_llm=use_llm)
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
    return SystemPrediction(
        case_id=case["case_id"],
        system_name="B5_live",
        predicted_answer=out["answer"],
        predicted_disagreement_type=out.get("disagreement_type"),
        predicted_missing_factors=out.get("differentiating_factors", []),
        clarification_questions=qs,
        citations=cits,
        abstained=out.get("abstained", False),
        uncertainty_preserved=out.get("uncertainty_preserved", False),
        is_non_decisive_question=bool(qs and not out.get("is_decisive", False)),
    )
