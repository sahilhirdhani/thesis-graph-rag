from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any, Optional

from dotenv import load_dotenv
from tqdm import tqdm

from src.ingest.knowledge_extractor import (
    FACTOR_CATALOG,
    extract_conditions_from_text,
    extract_recommendation_from_passage,
    validate_dependencies,
    validate_provenance,
)
from src.kg.neo4j_client import get_driver, init_constraints, load_extracted_knowledge, load_guidelines_and_passages
from src.kg.schema import (
    ClassifiedSentence,
    ConditionNode,
    EdgeType,
    EvidenceNode,
    ExtractedKnowledgeBundle,
    GraphEdge,
    InterventionNode,
    PatientFactorCategory,
    PatientFactorNode,
    RecommendationNode,
    SentenceDependency,
    SourcePassageNode,
)

ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DIR = ROOT / "data" / "processed"
PASSAGES_PATH = PROCESSED_DIR / "passages.jsonl"
SENTENCES_PATH = PROCESSED_DIR / "sentences.jsonl"
DEPS_PATH = PROCESSED_DIR / "dependencies.jsonl"
BUNDLE_PATH = PROCESSED_DIR / "knowledge_bundle.json"

load_dotenv(ROOT / ".env")

ACTIONABLE_REGEX = re.compile(
    r"\b(we recommend|we suggest|is recommended|are recommended|do not offer|"
    r"offer an?|consider\s+(?:initiating|investigating|using|offering|reducing|referring|discussing|a\s+reference)|"
    r"should be referred|discontinue|stop\s+renin|interpret\s+eGFR\w*\s+with\s+caution)\b",
    re.IGNORECASE,
)

NUMBERED_RULE_REGEX = re.compile(
    r"^(?:Recommendation\s+\d+\.\d+|Practice Point\s+\d+\.\d+|11\.\d+[a-z]?\s|1\.\d+\.\d+\s)",
    re.IGNORECASE,
)

# Canonical factor aliases -> FACTOR_CATALOG keys
FACTOR_ALIAS_MAP: dict[str, str] = {
    "acr": "uacr",
    "uacr": "uacr",
    "urine acr": "uacr",
    "urinary albumin": "uacr",
    "albuminuria": "uacr",
    "egfr": "egfr",
    "gfr": "egfr",
    "egfrcr": "egfr",
    "egfrcys": "egfr",
    "potassium": "serum_potassium",
    "serum potassium": "serum_potassium",
    "k+": "serum_potassium",
    "hyperkalemia": "serum_potassium",
    "hyperkalaemia": "serum_potassium",
    "sbp": "sbp",
    "systolic blood pressure": "sbp",
    "hba1c": "hba1c",
    "hb": "hemoglobin",
    "hemoglobin": "hemoglobin",
    "haemoglobin": "hemoglobin",
    "ferritin": "serum_ferritin",
    "serum ferritin": "serum_ferritin",
    "bicarbonate": "serum_bicarbonate",
    "serum bicarbonate": "serum_bicarbonate",
    "t2d": "diabetes_type",
    "t2dm": "diabetes_type",
    "type 2 diabetes": "diabetes_type",
    "diabetes": "diabetes_type",
    "adpkd": "adpkd",
    "polycystic kidney disease": "adpkd",
    "pregnancy": "pregnancy",
    "pregnant": "pregnancy",
    "dialysis": "dialysis",
    "kidney transplant": "kidney_transplant",
    "heart failure": "heart_failure",
    "frailty": "frailty",
    "age": "age",
}

# Specific interventions -> class hierarchy (IS_CLASS_OF)
INTERVENTION_TAXONOMY: list[InterventionNode] = [
    InterventionNode(intervention_id="INT_SGLT2I", canonical_name="SGLT2 inhibitor", drug_class="SGLT2i", action_type="drug"),
    InterventionNode(intervention_id="INT_DAPAGLIFLOZIN", canonical_name="Dapagliflozin", drug_class="SGLT2i", parent_intervention_id="INT_SGLT2I", action_type="drug"),
    InterventionNode(intervention_id="INT_EMPAGLIFLOZIN", canonical_name="Empagliflozin", drug_class="SGLT2i", parent_intervention_id="INT_SGLT2I", action_type="drug"),
    InterventionNode(intervention_id="INT_CANAGLIFLOZIN", canonical_name="Canagliflozin", drug_class="SGLT2i", parent_intervention_id="INT_SGLT2I", action_type="drug"),
    InterventionNode(intervention_id="INT_NSMRA", canonical_name="Finerenone (ns-MRA)", drug_class="ns-MRA", action_type="drug"),
    InterventionNode(intervention_id="INT_FINERENONE", canonical_name="Finerenone", drug_class="ns-MRA", parent_intervention_id="INT_NSMRA", action_type="drug"),
    InterventionNode(intervention_id="INT_RASI", canonical_name="RAS inhibitor (ACEi/ARB)", drug_class="RASi", action_type="drug"),
    InterventionNode(intervention_id="INT_ACEI", canonical_name="ACE inhibitor", drug_class="RASi", parent_intervention_id="INT_RASI", action_type="drug"),
    InterventionNode(intervention_id="INT_ARB", canonical_name="ARB", drug_class="RASi", parent_intervention_id="INT_RASI", action_type="drug"),
    InterventionNode(intervention_id="INT_GLP1", canonical_name="GLP-1 receptor agonist", drug_class="GLP-1 RA", action_type="drug"),
    InterventionNode(intervention_id="INT_STATIN", canonical_name="Statin", drug_class="Statin", action_type="drug"),
    InterventionNode(intervention_id="INT_SU", canonical_name="Sulfonylurea", drug_class="Sulfonylurea", action_type="drug"),
    InterventionNode(intervention_id="INT_INSULIN", canonical_name="Insulin", drug_class="Insulin", action_type="drug"),
]

SPECIFIC_DRUG_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bdapagliflozin\b", re.I), "INT_DAPAGLIFLOZIN"),
    (re.compile(r"\bempagliflozin\b", re.I), "INT_EMPAGLIFLOZIN"),
    (re.compile(r"\bcanagliflozin\b", re.I), "INT_CANAGLIFLOZIN"),
    (re.compile(r"\bfinerenone\b", re.I), "INT_FINERENONE"),
    (re.compile(r"\bace\s+inhibitor|acei\b", re.I), "INT_ACEI"),
    (re.compile(r"\b(?:arb|angiotensin[- ]receptor\s+blocker)\b", re.I), "INT_ARB"),
]


def _detect_llm_model() -> Optional[str]:
    explicit = os.getenv("LLM_MODEL", "").strip()
    if explicit and explicit != "...":
        return explicit
    for env_key, model_name in [
        ("GEMINI_API_KEY", "gemini/gemini-2.0-flash"),
        ("OPENAI_API_KEY", "gpt-4o-mini"),
        ("ANTHROPIC_API_KEY", "claude-3-5-haiku-latest"),
    ]:
        val = os.getenv(env_key, "").strip()
        if val and not val.startswith("your_") and val != "...":
            return model_name
    return None


def filter_actionable_passages(passages: list[SourcePassageNode]) -> list[SourcePassageNode]:
    """Filter ~1,137 passages down to actionable Recommendation / Exception / Monitoring chunks."""
    selected: list[SourcePassageNode] = []
    for p in passages:
        if p.parent_passage_id is not None:
            continue
        if p.passage_type in ("RECOMMENDATION", "EXCEPTION", "MONITORING"):
            selected.append(p)
        elif p.passage_type in ("GENERAL", "SUPPORTING_CONTEXT"):
            if ACTIONABLE_REGEX.search(p.verbatim_text):
                selected.append(p)
            elif NUMBERED_RULE_REGEX.match(p.verbatim_text.strip()) and len(p.verbatim_text.split()) >= 8:
                selected.append(p)
    return selected


def normalize_condition(cond: ConditionNode) -> ConditionNode:
    """Normalize PatientFactor names and units (e.g., uACR mg/g -> mg/mmol)."""
    attr_key = FACTOR_ALIAS_MAP.get(cond.attribute.strip().lower(), cond.attribute.strip().lower())
    cname, _, _, def_unit = FACTOR_CATALOG.get(
        attr_key, (cond.attribute, PatientFactorCategory.LAB, "categorical", cond.unit)
    )
    fid = f"FACTOR_{attr_key}" if attr_key in FACTOR_CATALOG else cond.factor_id

    norm_val = cond.value
    norm_unit = cond.unit or def_unit

    # Convert uACR mg/g <-> canonical mg/mmol (1 mg/mmol ≈ 8.84 mg/g)
    if attr_key == "uacr":
        norm_unit = "mg/mmol"
        if cond.unit and "mg/g" in cond.unit.lower():
            try:
                nums = [round(float(x) / 8.84, 1) for x in re.split(r"[-–]", cond.value)]
                norm_val = "-".join(str(n) for n in nums)
            except ValueError:
                pass
    elif attr_key == "hemoglobin":
        norm_unit = "g/L"
        if cond.unit and "g/dl" in cond.unit.lower():
            try:
                norm_val = str(round(float(cond.value) * 10, 1))
            except ValueError:
                pass

    return cond.model_copy(
        update={
            "attribute": cname,
            "factor_id": fid,
            "normalized_value": norm_val,
            "normalized_unit": norm_unit,
        }
    )


def _llm_extract_passage(passage: SourcePassageNode, model_name: str) -> Optional[dict[str, Any]]:
    """Use 1 LLM via litellm to extract structured recommendation & conditions in JSON."""
    try:
        import litellm
    except ImportError:
        return None

    prompt = (
        "Extract clinical guideline structure ONLY from the text below. Do NOT invent thresholds.\n"
        "Return JSON with keys: recommendation ({action, action_type, direction, strength, target_population}), "
        "conditions (list of {role, attribute, operator, value, unit, logic_group}), "
        "evidence ({certainty, outcomes, benefit_risk_summary}).\n\n"
        f"Source ({passage.source_ref}):\n{passage.verbatim_text}"
    )
    try:
        resp = litellm.completion(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.0,
            max_tokens=700,
        )
        content = resp.choices[0].message.content
        return json.loads(content) if content else None
    except Exception:
        return None


def _build_semantic_edges(bundle: ExtractedKnowledgeBundle) -> list[GraphEdge]:
    """Wire APPLIES_TO, IS_CLASS_OF, INTERACTS_WITH, SUPERSEDES, CONTRADICTS, DIFFERS_DUE_TO, REQUIRES_CLARIFICATION."""
    edges: list[GraphEdge] = []
    conds_by_rec: dict[str, list[ConditionNode]] = {}
    for c in bundle.conditions:
        conds_by_rec.setdefault(c.rec_id, []).append(c)

    ev_by_passage = {e.passage_id: e for e in bundle.evidences}

    # 1. IS_CLASS_OF for Intervention taxonomy
    for interv in bundle.interventions:
        if interv.parent_intervention_id:
            edges.append(
                GraphEdge(
                    edge_type=EdgeType.IS_CLASS_OF,
                    source_label="Intervention",
                    source_id=interv.intervention_id,
                    target_label="Intervention",
                    target_id=interv.parent_intervention_id,
                )
            )

    # 2. INTERACTS_WITH (guideline-grounded drug interactions / co-prescribing rules)
    int_ids = {i.intervention_id for i in bundle.interventions}
    interaction_rules = [
        ("INT_ACEI", "INT_ARB", {"interaction": "DO_NOT_COMBINE", "source": "NICE NG203 1.6.12"}),
        ("INT_SGLT2I", "INT_SU", {"interaction": "REDUCE_SU_50_PCT_IF_HBA1C_LT_58", "source": "UKKA 2023 p.4"}),
        ("INT_SGLT2I", "INT_INSULIN", {"interaction": "REDUCE_INSULIN_20_PCT_IF_HBA1C_LT_58", "source": "UKKA 2023 p.4"}),
        ("INT_RASI", "INT_NSMRA", {"interaction": "ADD_ON_MONITOR_POTASSIUM", "source": "KDIGO PP 3.8.2"}),
        ("INT_RASI", "INT_SGLT2I", {"interaction": "CO_PRESCRIBE_STANDARD", "source": "UKKA 2023 p.4"}),
    ]
    for src_i, tgt_i, props in interaction_rules:
        if src_i in int_ids and tgt_i in int_ids:
            edges.append(
                GraphEdge(
                    edge_type=EdgeType.INTERACTS_WITH,
                    source_label="Intervention",
                    source_id=src_i,
                    target_label="Intervention",
                    target_id=tgt_i,
                    properties=props,
                )
            )

    # 3. APPLIES_TO (Recommendation -> target disease/population PatientFactor)
    factor_ids = {f.factor_id for f in bundle.patient_factors}
    for r in bundle.recommendations:
        if "FACTOR_ckd" in factor_ids:
            edges.append(
                GraphEdge(
                    edge_type=EdgeType.APPLIES_TO,
                    source_label="Recommendation",
                    source_id=r.rec_id,
                    target_label="PatientFactor",
                    target_id="FACTOR_ckd",
                    properties={"population": r.target_population},
                )
            )
        if "diabetes" in r.target_population.lower() and "FACTOR_diabetes_type" in factor_ids:
            edges.append(
                GraphEdge(
                    edge_type=EdgeType.APPLIES_TO,
                    source_label="Recommendation",
                    source_id=r.rec_id,
                    target_label="PatientFactor",
                    target_id="FACTOR_diabetes_type",
                    properties={"population": r.target_population},
                )
            )

    # 4. SUPERSEDES (ADA_2025 -> ADA_2024 on matching 11.x code or shared intervention)
    ada25 = [r for r in bundle.recommendations if r.guideline_id == "ADA_2025"]
    ada24 = [r for r in bundle.recommendations if r.guideline_id == "ADA_2024"]
    seen_supersedes: set[tuple[str, str]] = set()
    for r25 in ada25:
        code25 = re.search(r"11\.\d+", r25.rec_id)
        for r24 in ada24:
            code24 = re.search(r"11\.\d+", r24.rec_id)
            same_code = bool(code25 and code24 and code25.group(0) == code24.group(0))
            same_int = bool(r25.intervention_id and r25.intervention_id == r24.intervention_id)
            if (same_code or same_int) and (r25.rec_id, r24.rec_id) not in seen_supersedes:
                seen_supersedes.add((r25.rec_id, r24.rec_id))
                edges.append(
                    GraphEdge(
                        edge_type=EdgeType.SUPERSEDES,
                        source_label="Recommendation",
                        source_id=r25.rec_id,
                        target_label="Recommendation",
                        target_id=r24.rec_id,
                        properties={"reason": "ADA 2025 supersedes ADA 2024"},
                    )
                )

    # 5. Cross-guideline CONTRADICTS, DIFFERS_DUE_TO, and REQUIRES_CLARIFICATION
    int_parent_map = {i.intervention_id: (i.parent_intervention_id or i.intervention_id) for i in bundle.interventions}
    by_class: dict[str, list[RecommendationNode]] = {}
    for r in bundle.recommendations:
        if r.intervention_id and r.intervention_id != "INT_MONITOR":
            cls_id = int_parent_map.get(r.intervention_id, r.intervention_id)
            by_class.setdefault(cls_id, []).append(r)

    def _is_pediatric(pop: str) -> bool:
        return bool(re.search(r"\b(child|children|pediatric|adolescent|young people)\b", pop, re.I))

    seen_pairs: set[tuple[str, str]] = set()
    seen_clarify: set[tuple[str, str]] = set()
    for cls_id, recs in by_class.items():
        for i, ra in enumerate(recs):
            for rb in recs[i + 1 :]:
                if ra.guideline_id == rb.guideline_id:
                    continue
                if {ra.guideline_id, rb.guideline_id} == {"ADA_2024", "ADA_2025"}:
                    continue
                # Never pair pediatric-only vs adult-only recommendations as conflicts
                if _is_pediatric(ra.target_population) != _is_pediatric(rb.target_population):
                    continue
                pair = tuple(sorted([ra.rec_id, rb.rec_id]))
                if pair in seen_pairs:
                    continue

                ca = conds_by_rec.get(ra.rec_id, [])
                cb = conds_by_rec.get(rb.rec_id, [])
                sig_a = {(c.factor_id, c.operator, c.normalized_value, c.role) for c in ca if c.factor_id}
                sig_b = {(c.factor_id, c.operator, c.normalized_value, c.role) for c in cb if c.factor_id}
                diff_sigs = sig_a ^ sig_b

                eva = ev_by_passage.get(ra.passage_id)
                evb = ev_by_passage.get(rb.passage_id)
                direction_conflict = ra.direction != rb.direction
                # Require either opposing directions or differing threshold/eligibility conditions
                factors_a = {c.factor_id for c in ca if c.factor_id}
                factors_b = {c.factor_id for c in cb if c.factor_id}
                shared_factor_diff = bool((factors_a & factors_b) and diff_sigs)
                unique_gating_cond = bool(diff_sigs) and (len(ca) > 0 and len(cb) > 0)
                evidence_conflict = bool(eva and evb and eva.certainty != evb.certainty and "Ungraded" not in (eva.certainty, evb.certainty))

                if not (direction_conflict or shared_factor_diff or unique_gating_cond):
                    continue

                seen_pairs.add(pair)
                edges.append(
                    GraphEdge(
                        edge_type=EdgeType.CONTRADICTS,
                        source_label="Recommendation",
                        source_id=ra.rec_id,
                        target_label="Recommendation",
                        target_id=rb.rec_id,
                        properties={
                            "intervention_class": cls_id,
                            "direction_conflict": direction_conflict,
                        },
                    )
                )

                # Grounded DIFFERS_DUE_TO -> differing Condition nodes (only for differing signatures)
                diff_factors: set[str] = set()
                for c in ca:
                    sig = (c.factor_id, c.operator, c.normalized_value, c.role)
                    if c.factor_id and sig in diff_sigs:
                        diff_factors.add(c.factor_id)
                        edges.append(
                            GraphEdge(
                                edge_type=EdgeType.DIFFERS_DUE_TO,
                                source_label="Recommendation",
                                source_id=ra.rec_id,
                                target_label="Condition",
                                target_id=c.cond_id,
                                properties={"diff_type": "applicability", "passage_id": c.passage_id},
                            )
                        )
                for c in cb:
                    sig = (c.factor_id, c.operator, c.normalized_value, c.role)
                    if c.factor_id and sig in diff_sigs:
                        diff_factors.add(c.factor_id)
                        edges.append(
                            GraphEdge(
                                edge_type=EdgeType.DIFFERS_DUE_TO,
                                source_label="Recommendation",
                                source_id=rb.rec_id,
                                target_label="Condition",
                                target_id=c.cond_id,
                                properties={"diff_type": "applicability", "passage_id": c.passage_id},
                            )
                        )

                if evidence_conflict and eva and evb:
                    edges.append(
                        GraphEdge(
                            edge_type=EdgeType.DIFFERS_DUE_TO,
                            source_label="Recommendation",
                            source_id=ra.rec_id,
                            target_label="Evidence",
                            target_id=eva.evidence_id,
                            properties={"diff_type": "evidence", "passage_id": eva.passage_id},
                        )
                    )

                for fid in sorted(diff_factors):
                    if (ra.rec_id, fid) not in seen_clarify:
                        seen_clarify.add((ra.rec_id, fid))
                        edges.append(
                            GraphEdge(
                                edge_type=EdgeType.REQUIRES_CLARIFICATION,
                                source_label="Recommendation",
                                source_id=ra.rec_id,
                                target_label="PatientFactor",
                                target_id=fid,
                                properties={"competing_rec_id": rb.rec_id},
                            )
                        )

    return edges


def extract_and_build_layer2(
    passages: list[SourcePassageNode],
    sentences: list[ClassifiedSentence],
    dependencies: list[SentenceDependency],
    use_llm: bool = True,
) -> ExtractedKnowledgeBundle:
    """Filter actionable passages, extract via 1 LLM + deterministic fallback, normalize, and wire KG edges."""
    actionable = filter_actionable_passages(passages)
    llm_model = _detect_llm_model() if use_llm else None
    print(f"[extract_and_load] actionable passages: {len(actionable)}/{len(passages)} | llm={llm_model or 'deterministic-only'}")

    sentences_by_id = {s.sentence_id: s for s in sentences}
    valid_deps, dep_rejects = validate_dependencies(dependencies, sentences_by_id)

    bundle = ExtractedKnowledgeBundle(
        validated_dependencies=valid_deps,
        rejected_items=list(dep_rejects),
    )

    interventions_map: dict[str, InterventionNode] = {i.intervention_id: i for i in INTERVENTION_TAXONOMY}
    factors_map: dict[str, PatientFactorNode] = {
        f"FACTOR_{k}": PatientFactorNode(
            factor_id=f"FACTOR_{k}",
            canonical_name=v[0],
            category=v[1],
            value_type=v[2],  # type: ignore[arg-type]
            unit=v[3],
        )
        for k, v in FACTOR_CATALOG.items()
    }
    seen_rec_ids: set[str] = set()
    llm_hits = 0

    pbar = tqdm(actionable, desc="[extract_and_load] passages", unit="passage")
    for p in pbar:
        rec, matched_int, ev = extract_recommendation_from_passage(p)
        if rec is None:
            continue

        # Check for specific drug mention (e.g. dapagliflozin -> IS_CLASS_OF -> INT_SGLT2I)
        for pat, spec_id in SPECIFIC_DRUG_PATTERNS:
            if pat.search(p.verbatim_text):
                rec.intervention_id = spec_id
                break

        conds, groups, _ = extract_conditions_from_text(
            text=p.verbatim_text,
            rec_id=rec.rec_id,
            passage_id=p.passage_id,
            sentence_ids=p.sentence_ids,
            page_number=p.page_number,
            source_ref=p.source_ref,
        )

        # Optional 1-LLM enrichment for ambiguous/conditionless actionable passages
        if llm_model and (not conds or rec.uncertain):
            llm_out = _llm_extract_passage(p, llm_model)
            if llm_out:
                llm_hits += 1
                pbar.set_postfix(llm_hits=llm_hits)
                for idx, lc in enumerate(llm_out.get("conditions", []), start=len(conds) + 1):
                    try:
                        conds.append(
                            ConditionNode(
                                cond_id=f"{p.passage_id}_llm_cond_{idx}",
                                rec_id=rec.rec_id,
                                role=lc.get("role", "inclusion"),
                                attribute=str(lc["attribute"]),
                                operator=lc.get("operator", "=="),
                                value=str(lc["value"]),
                                unit=lc.get("unit"),
                                logic_group=lc.get("logic_group", "AND"),
                                passage_id=p.passage_id,
                                sentence_ids=p.sentence_ids,
                                page_number=p.page_number,
                                source_ref=p.source_ref,
                                confidence=0.80,
                            )
                        )
                    except Exception:
                        pass

        # Normalize all conditions + factors + units
        norm_conds = [normalize_condition(c) for c in conds]
        for nc in norm_conds:
            if nc.factor_id and nc.factor_id not in factors_map:
                factors_map[nc.factor_id] = PatientFactorNode(
                    factor_id=nc.factor_id,
                    canonical_name=nc.attribute,
                    category=PatientFactorCategory.LAB,
                    value_type="categorical",
                    unit=nc.normalized_unit,
                )

        rec_ok, valid_conds, prov_rejects = validate_provenance(rec, norm_conds, p)
        bundle.rejected_items.extend(prov_rejects)
        if not rec_ok:
            continue

        if rec.rec_id in seen_rec_ids:
            rec.rec_id = f"{rec.rec_id}_{p.passage_id}"
            for vc in valid_conds:
                vc.rec_id = rec.rec_id
        seen_rec_ids.add(rec.rec_id)

        bundle.recommendations.append(rec)
        bundle.conditions.extend(valid_conds)
        bundle.condition_groups.extend(groups)
        if ev is not None:
            bundle.evidences.append(ev)
        if matched_int is not None and matched_int.intervention_id not in interventions_map:
            interventions_map[matched_int.intervention_id] = matched_int

    bundle.patient_factors = list(factors_map.values())
    bundle.interventions = list(interventions_map.values())
    bundle.semantic_edges = _build_semantic_edges(bundle)
    return bundle


def main() -> None:
    passages = [SourcePassageNode(**json.loads(l)) for l in PASSAGES_PATH.open("r", encoding="utf-8") if l.strip()]
    sentences = [ClassifiedSentence(**json.loads(l)) for l in SENTENCES_PATH.open("r", encoding="utf-8") if l.strip()]
    deps = [SentenceDependency(**json.loads(l)) for l in DEPS_PATH.open("r", encoding="utf-8") if l.strip()]

    bundle = extract_and_build_layer2(passages, sentences, deps, use_llm=True)
    BUNDLE_PATH.write_text(bundle.model_dump_json(indent=2), encoding="utf-8")
    print(
        f"[extract_and_load] {len(bundle.recommendations)} recs, {len(bundle.conditions)} conds, "
        f"{len(bundle.patient_factors)} factors, {len(bundle.interventions)} interventions, "
        f"{len(bundle.semantic_edges)} cross/semantic edges, {len(bundle.rejected_items)} rejected"
    )

    drv = get_driver()
    try:
        drv.verify_connectivity()
        init_constraints(drv)
        load_guidelines_and_passages(drv, replace_passages=True)
        load_extracted_knowledge(drv, bundle)
    finally:
        drv.close()


if __name__ == "__main__":
    main()
