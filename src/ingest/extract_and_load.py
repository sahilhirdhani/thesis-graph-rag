from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field
from tqdm import tqdm

from src.engine.llm_router import cached_structured_llm_call, detect_llm_model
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
    ConditionGroup,
    ConditionNode,
    EdgeType,
    ExtractedKnowledgeBundle,
    GraphEdge,
    InterventionNode,
    NodeLabel,
    PatientFactorCategory,
    PatientFactorNode,
    RecommendationNode,
    SentenceDependency,
    SentenceType,
    SourcePassageNode,
)

ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DIR = ROOT / "data" / "processed"
PASSAGES_PATH = PROCESSED_DIR / "passages.jsonl"
SENTENCES_PATH = PROCESSED_DIR / "sentences.jsonl"
DEPS_PATH = PROCESSED_DIR / "dependencies.jsonl"
BUNDLE_PATH = PROCESSED_DIR / "knowledge_bundle.json"

ACTIONABLE_REGEX = re.compile(
    r"\b(we recommend|we suggest|is recommended|are recommended|do not offer|"
    r"offer an?|consider\s+(?:initiating|investigating|using|offering|reducing|referring|discussing|a\s+reference|withholding)|"
    r"should be referred|should be advised|discontinue|stop\s+renin|interpret\s+eGFR\w*\s+with\s+caution|"
    r"can be used to determine need for nephrology)\b",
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
    InterventionNode(intervention_id="INT_ANTIPLATELET", canonical_name="Low-dose aspirin / antiplatelet", drug_class="Antiplatelet", action_type="drug"),
    InterventionNode(intervention_id="INT_REFERRAL", canonical_name="Nephrology referral", action_type="referral"),
    InterventionNode(intervention_id="INT_BP_TARGET", canonical_name="Blood pressure management", action_type="monitoring"),
    InterventionNode(intervention_id="INT_PROTEIN", canonical_name="Dietary protein target", action_type="lifestyle"),
    InterventionNode(intervention_id="INT_PROTEINURIA_TEST", canonical_name="Albuminuria / dipstick testing", action_type="diagnostic"),
    InterventionNode(intervention_id="INT_GFR_ASSESSMENT", canonical_name="GFR estimation / cystatin C", action_type="diagnostic"),
    InterventionNode(intervention_id="INT_MONITOR_FREQ", canonical_name="CKD monitoring frequency", action_type="monitoring"),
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


class ExtractedConditionItem(BaseModel):
    role: Literal["inclusion", "exclusion", "context"]
    attribute: str
    operator: Literal["==", "!=", ">", ">=", "<", "<=", "in", "between"]
    value: str
    unit: Optional[str] = None
    logic_group: Literal["AND", "OR", "NOT"] = "AND"


class ExtractedPassagePayload(BaseModel):
    action: str
    direction: Literal["recommend", "against", "conditional"]
    target_population: str
    conditions: list[ExtractedConditionItem] = Field(default_factory=list)


def filter_actionable_passages(passages: list[SourcePassageNode]) -> list[SourcePassageNode]:
    """Filter passages down to actionable chunks, expanding mega-parents (>4000 chars) into their children."""
    mega_parents = {
        p.passage_id
        for p in passages
        if p.parent_passage_id is None and len(p.verbatim_text) > 4000
    }
    has_children = {p.parent_passage_id for p in passages if p.parent_passage_id in mega_parents}

    selected: list[SourcePassageNode] = []
    for p in passages:
        if p.parent_passage_id is not None:
            if p.parent_passage_id not in has_children:
                continue
        elif p.passage_id in has_children:
            continue

        if p.passage_type in ("RECOMMENDATION", "EXCEPTION", "MONITORING"):
            selected.append(p)
        elif p.passage_type in ("GENERAL", "SUPPORTING_CONTEXT"):
            if (
                NUMBERED_RULE_REGEX.match(p.verbatim_text.strip()) and len(p.verbatim_text.split()) >= 8
            ) or ACTIONABLE_REGEX.search(p.verbatim_text[:300]):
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
                direction_conflict = ra.direction != rb.direction and ("against" in (ra.direction, rb.direction))
                shared_factors = {c.factor_id for c in ca if c.factor_id} & {c.factor_id for c in cb if c.factor_id}
                shared_sig_a = {s for s in sig_a if s[0] in shared_factors}
                shared_sig_b = {s for s in sig_b if s[0] in shared_factors}
                shared_factor_diff = bool(shared_factors and (shared_sig_a != shared_sig_b))
                evidence_conflict = bool(
                    (eva and evb and eva.certainty != evb.certainty and "Ungraded" not in (eva.certainty, evb.certainty))
                    or ra.strength_level != rb.strength_level
                )

                if not (direction_conflict or shared_factor_diff or evidence_conflict):
                    continue

                seen_pairs.add(pair)
                edges.append(
                    GraphEdge(
                        edge_type=EdgeType.CONTRADICTS,
                        source_label=NodeLabel.RECOMMENDATION,
                        source_id=ra.rec_id,
                        target_label=NodeLabel.RECOMMENDATION,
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


_EXTRACTION_SENTENCE_TYPES: set[SentenceType] = {
    SentenceType.RECOMMENDATION,
    SentenceType.CONDITION,
    SentenceType.POPULATION,
    SentenceType.EXCEPTION,
    SentenceType.CONTRAINDICATION,
    SentenceType.MONITORING,
}


def _condense_passage_for_extraction(
    passage: SourcePassageNode,
    sentences_by_id: dict[str, ClassifiedSentence],
    max_chars: int = 900,
) -> str:
    """Keep rule, condition, population, and contraindication sentences while dropping rationale noise."""
    selected: list[str] = []
    total_len = 0
    for sid in passage.sentence_ids:
        sent = sentences_by_id.get(sid)
        if sent is None or sent.sentence_type not in _EXTRACTION_SENTENCE_TYPES:
            continue
        piece = sent.text.strip()
        if not piece:
            continue
        if selected and total_len + len(piece) + 1 > max_chars:
            break
        selected.append(piece)
        total_len += len(piece) + 1
    if selected:
        return " ".join(selected)[:max_chars]
    return passage.verbatim_text[:max_chars]


def _build_llm_conditions(
    payload: ExtractedPassagePayload,
    rec_id: str,
    passage: SourcePassageNode,
) -> tuple[list[ConditionNode], list[ConditionGroup]]:
    """Convert structured LLM payload items into ConditionNode and ConditionGroup objects."""
    root_gid = f"{passage.passage_id}_grp_root"
    groups_map: dict[str, ConditionGroup] = {
        root_gid: ConditionGroup(group_id=root_gid, logic_op="AND", description="Root eligibility group")
    }
    conds: list[ConditionNode] = []
    for idx, item in enumerate(payload.conditions, start=1):
        gid = root_gid
        parent_gid: Optional[str] = None
        if item.logic_group in ("OR", "NOT"):
            gid = f"{passage.passage_id}_grp_{item.logic_group.lower()}"
            parent_gid = root_gid
            if gid not in groups_map:
                groups_map[gid] = ConditionGroup(
                    group_id=gid,
                    logic_op=item.logic_group,
                    parent_group_id=root_gid,
                    description=f"{item.logic_group} branch",
                )
        conds.append(
            ConditionNode(
                cond_id=f"{passage.passage_id}_llm_cond_{idx}",
                rec_id=rec_id,
                role=item.role,
                attribute=item.attribute,
                operator=item.operator,
                value=item.value,
                unit=item.unit,
                logic_group=item.logic_group,
                group_id=gid,
                parent_group_id=parent_gid,
                passage_id=passage.passage_id,
                sentence_ids=passage.sentence_ids,
                page_number=passage.page_number,
                source_ref=passage.source_ref,
                confidence=0.85,
            )
        )
    return conds, list(groups_map.values())


def _normalize_and_validate_conditions(
    conds: list[ConditionNode],
    rec: RecommendationNode,
    passage: SourcePassageNode,
    factors_map: dict[str, PatientFactorNode],
) -> tuple[bool, list[ConditionNode], list[dict]]:
    """Normalize condition attributes/units, register factors, and run provenance validation."""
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
    return validate_provenance(rec, norm_conds, passage)


def extract_and_build_layer2(
    passages: list[SourcePassageNode],
    sentences: list[ClassifiedSentence],
    dependencies: list[SentenceDependency],
    use_llm: bool = True,
) -> ExtractedKnowledgeBundle:
    """Filter actionable passages, extract via structured LLM + deterministic fallback, normalize, and wire KG edges."""
    actionable = filter_actionable_passages(passages)
    llm_model = detect_llm_model() if use_llm else None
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
    int_parent_lookup = {i.intervention_id: (i.parent_intervention_id or i.intervention_id) for i in INTERVENTION_TAXONOMY}
    for p in pbar:
        rec, matched_int, ev = extract_recommendation_from_passage(p, allow_actionable=True)
        if rec is None:
            continue

        # Scope condition & specific drug extraction to leading rule slice when passage is very long rationale/table text
        extract_text = p.verbatim_text[:1400] if len(p.verbatim_text) > 2200 else p.verbatim_text

        # Check for specific drug mention (only when compatible with primary matched class)
        for pat, spec_id in SPECIFIC_DRUG_PATTERNS:
            if pat.search(extract_text):
                spec_parent = int_parent_lookup.get(spec_id, spec_id)
                if rec.intervention_id is None or rec.intervention_id == spec_parent:
                    rec.intervention_id = spec_id
                break

        condensed_text = _condense_passage_for_extraction(p, sentences_by_id, max_chars=900)
        payload: Optional[ExtractedPassagePayload] = None
        if llm_model:
            prompt = (
                "Return valid JSON matching the schema. Extract ONLY explicit eligibility thresholds, "
                "contraindications, and patient factors directly stated as conditions for the recommendation "
                "in the text below. For numeric thresholds put ONLY the number or range in `value` "
                "(e.g. '20' or '30-60', never prose); for boolean conditions use 'true' or 'false'. "
                "Do NOT extract background rationale mentions or invent numbers.\n\n"
                f"Source ({p.source_ref}):\n{condensed_text}"
            )
            payload = cached_structured_llm_call(
                prompt,
                response_model=ExtractedPassagePayload,
                system_tag="layer2_extract",
                model=llm_model,
                max_tokens=450,
            )

        if payload is not None:
            llm_hits += 1
            pbar.set_postfix(llm_hits=llm_hits)
            if matched_int is None and payload.action.strip():
                rec.action = payload.action.strip()[:120]
            rec.direction = payload.direction
            if payload.target_population.strip():
                rec.target_population = payload.target_population.strip()[:120]
            conds, groups = _build_llm_conditions(payload, rec.rec_id, p)
        else:
            conds, groups, _ = extract_conditions_from_text(
                text=extract_text,
                rec_id=rec.rec_id,
                passage_id=p.passage_id,
                sentence_ids=p.sentence_ids,
                page_number=p.page_number,
                source_ref=p.source_ref,
            )

        rec_ok, valid_conds, prov_rejects = _normalize_and_validate_conditions(
            conds, rec, p, factors_map
        )
        bundle.rejected_items.extend(prov_rejects)
        if not rec_ok:
            continue

        # Preserve deterministic precision if all structured LLM conditions failed provenance
        if payload is not None and payload.conditions and not valid_conds:
            det_conds, det_groups, _ = extract_conditions_from_text(
                text=extract_text,
                rec_id=rec.rec_id,
                passage_id=p.passage_id,
                sentence_ids=p.sentence_ids,
                page_number=p.page_number,
                source_ref=p.source_ref,
            )
            det_ok, det_valid, det_rejects = _normalize_and_validate_conditions(
                det_conds, rec, p, factors_map
            )
            bundle.rejected_items.extend(det_rejects)
            if det_ok and det_valid:
                valid_conds = det_valid
                groups = det_groups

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
