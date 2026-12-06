from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Callable, Optional

from src.kg.schema import (
    ClassifiedSentence,
    ConditionGroup,
    ConditionNode,
    EvidenceNode,
    ExtractedKnowledgeBundle,
    InterventionNode,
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

# Canonical PatientFactor registry: (canonical_name, category, value_type, default_unit)
FACTOR_CATALOG: dict[str, tuple[str, PatientFactorCategory, str, Optional[str]]] = {
    "egfr": ("eGFR", PatientFactorCategory.LAB, "numeric", "mL/min/1.73m2"),
    "uacr": ("uACR", PatientFactorCategory.LAB, "numeric", "mg/mmol"),
    "serum_potassium": ("serum_potassium", PatientFactorCategory.LAB, "numeric", "mmol/L"),
    "hba1c": ("HbA1c", PatientFactorCategory.LAB, "numeric", "mmol/mol"),
    "sbp": ("SBP", PatientFactorCategory.SIGN, "numeric", "mmHg"),
    "hemoglobin": ("hemoglobin", PatientFactorCategory.LAB, "numeric", "g/L"),
    "serum_ferritin": ("serum_ferritin", PatientFactorCategory.LAB, "numeric", "micrograms/L"),
    "serum_bicarbonate": ("serum_bicarbonate", PatientFactorCategory.LAB, "numeric", "mmol/L"),
    "age": ("age", PatientFactorCategory.DEMOGRAPHIC, "numeric", "years"),
    "diabetes_type": ("diabetes_type", PatientFactorCategory.DISEASE, "categorical", None),
    "ckd": ("CKD", PatientFactorCategory.DISEASE, "boolean", None),
    "heart_failure": ("heart_failure", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "hypertension": ("hypertension", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "pregnancy": ("pregnancy", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "dialysis": ("dialysis", PatientFactorCategory.SETTING, "boolean", None),
    "kidney_transplant": ("kidney_transplant", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "adpkd": ("ADPKD", PatientFactorCategory.DISEASE, "boolean", None),
    "active_foot_disease": ("active_foot_disease", PatientFactorCategory.SYMPTOM, "boolean", None),
    "frailty": ("frailty", PatientFactorCategory.COMORBIDITY, "boolean", None),
}

# Canonical Interventions: (regex, intervention_id, canonical_name, drug_class, action_type)
INTERVENTION_PATTERNS: list[tuple[re.Pattern[str], str, str, Optional[str], str]] = [
    (re.compile(r"\b(sglt[- ]?2\s*inhibitor|sglt2i|dapagliflozin|empagliflozin|canagliflozin)\b", re.I), "INT_SGLT2I", "SGLT2 inhibitor", "SGLT2i", "drug"),
    (re.compile(r"\b(finerenone|nonsteroidal\s+(?:mra|mineralocorticoid))\b", re.I), "INT_NSMRA", "Finerenone (ns-MRA)", "ns-MRA", "drug"),
    (re.compile(r"\b(ace\s+inhibitor|acei|arb|angiotensin\s+receptor\s+blocker|renin[-–]angiotensin|rasi)\b", re.I), "INT_RASI", "RAS inhibitor (ACEi/ARB)", "RASi", "drug"),
    (re.compile(r"\b(glp[- ]?1\s*(?:ra|receptor\s+agonist)|glucagon-like\s+peptide\s+1)\b", re.I), "INT_GLP1", "GLP-1 receptor agonist", "GLP-1 RA", "drug"),
    (re.compile(r"\b(statin|atorvastatin|ezetimibe)\b", re.I), "INT_STATIN", "Statin", "Statin", "drug"),
    (re.compile(r"\b(aspirin|antiplatelet)\b", re.I), "INT_ANTIPLATELET", "Low-dose aspirin / antiplatelet", "Antiplatelet", "drug"),
    (re.compile(r"\b(esa|erythropoietic\s+stimulating)\b", re.I), "INT_ESA", "ESA therapy", "ESA", "drug"),
    (re.compile(r"\b(refer(?:ral|red)?\s+.*nephrolog)\b", re.I), "INT_REFERRAL", "Nephrology referral", None, "referral"),
    (re.compile(r"\b(blood\s+pressure|systolic\s+blood\s+pressure|sbp)\b", re.I), "INT_BP_TARGET", "Blood pressure management", None, "monitoring"),
    (re.compile(r"\b(protein\s+intake|low-protein\s+diet)\b", re.I), "INT_PROTEIN", "Dietary protein target", None, "lifestyle"),
    (re.compile(r"\b(monitor|recheck|repeat\s+these\s+measurements|assess\s+kidney\s+function)\b", re.I), "INT_MONITOR", "Clinical / lab monitoring", None, "monitoring"),
]

_OP_MAP = {
    ">=": ">=",
    "≥": ">=",
    "at least": ">=",
    "or more": ">=",
    "<=": "<=",
    "≤": "<=",
    ">": ">",
    "above": ">",
    "greater than": ">",
    "more than": ">",
    "<": "<",
    "below": "<",
    "under": "<",
    "less than": "<",
}


def _normalize_op(raw_op: str) -> str:
    return _OP_MAP.get(raw_op.strip().lower(), "==")


def _extract_strength_and_certainty(text: str) -> tuple[str, str]:
    m_grade = re.search(r"\b([12][A-D])\b", text)
    if m_grade:
        code = m_grade.group(1)
        lvl = "Strong" if code[0] == "1" else "Weak/Conditional"
        cert = {"A": "High", "B": "Moderate", "C": "Low", "D": "Very Low"}[code[1]]
        return f"{lvl} ({code})", cert
    m_ada = re.search(r"\b([A-C])\s*$", text.strip())
    if m_ada:
        cert = {"A": "High", "B": "Moderate", "C": "Low"}[m_ada.group(1)]
        return f"ADA Grade {m_ada.group(1)}", cert
    if re.search(r"\b(we recommend|is recommended|offer|do not offer)\b", text, re.I):
        return "Strong", "Ungraded"
    if re.search(r"\b(we suggest|consider)\b", text, re.I):
        return "Conditional", "Ungraded"
    return "Unspecified", "Ungraded"


def _extract_direction(text: str) -> str:
    if re.search(r"\b(do not offer|do not use|not recommended|should not|avoid|discontinue|stop)\b", text, re.I):
        return "against"
    if re.search(r"\b(we suggest|consider|may be|if\s+tolerated)\b", text, re.I):
        return "conditional"
    return "recommend"


def _extract_population(text: str) -> str:
    m = re.search(
        r"\b((?:in|for)\s+(?:nonpregnant\s+)?(?:adults|children|young people|people|patients|individuals)[^.,;]{0,80})",
        text,
        re.I,
    )
    return m.group(1).strip() if m else "Adults with CKD"


# ---------------------------------------------------------------------------
# Priority 1 & 5: Condition Extraction + Logical Condition Grouping
# ---------------------------------------------------------------------------
def extract_conditions_from_text(
    text: str,
    rec_id: str,
    passage_id: str,
    sentence_ids: list[str],
    page_number: int,
    source_ref: str,
    default_role: str = "inclusion",
) -> tuple[list[ConditionNode], list[ConditionGroup], dict[str, PatientFactorNode]]:
    """Extract structured ConditionNodes with attributes, operators, units, roles, and AND/OR/NOT groups."""
    conditions: list[ConditionNode] = []
    groups: list[ConditionGroup] = []
    factors: dict[str, PatientFactorNode] = {}

    root_gid = f"{passage_id}_grp_root"
    has_or = bool(re.search(r"\b(or|either)\b", text, re.I))
    groups.append(
        ConditionGroup(
            group_id=root_gid,
            logic_op="OR" if has_or and not re.search(r"\band\b", text, re.I) else "AND",
            parent_group_id=None,
            description="Root eligibility group",
        )
    )

    or_gid: Optional[str] = None
    if has_or and re.search(r"\band\b", text, re.I):
        or_gid = f"{passage_id}_grp_or"
        groups.append(ConditionGroup(group_id=or_gid, logic_op="OR", parent_group_id=root_gid, description="Alternative branch"))

    excl_gid: Optional[str] = None
    if re.search(r"\b(unless|except|exclud(?:e|es|ing)|contraindicated|do not)\b", text, re.I):
        excl_gid = f"{passage_id}_grp_not"
        groups.append(ConditionGroup(group_id=excl_gid, logic_op="NOT", parent_group_id=root_gid, description="Exclusion/exception branch"))

    c_idx = 0

    def _add_cond(
        fkey: str,
        op: str,
        val: str,
        unit: Optional[str],
        role: str,
        logic: str,
        gid: str,
        conf: float = 0.90,
        uncertain: bool = False,
    ) -> None:
        nonlocal c_idx
        c_idx += 1
        cname, cat, vtype, def_unit = FACTOR_CATALOG[fkey]
        fid = f"FACTOR_{fkey}"
        factors[fid] = PatientFactorNode(
            factor_id=fid,
            canonical_name=cname,
            category=cat,
            value_type=vtype,  # type: ignore[arg-type]
            unit=unit or def_unit,
        )
        conditions.append(
            ConditionNode(
                cond_id=f"{passage_id}_cond_{c_idx}",
                rec_id=rec_id,
                role=role,  # type: ignore[arg-type]
                attribute=cname,
                operator=op,  # type: ignore[arg-type]
                value=val,
                unit=unit or def_unit,
                logic_group=logic,  # type: ignore[arg-type]
                group_id=gid,
                parent_group_id=root_gid if gid != root_gid else None,
                factor_id=fid,
                passage_id=passage_id,
                sentence_ids=sentence_ids,
                page_number=page_number,
                source_ref=source_ref,
                confidence=conf,
                uncertain=uncertain,
                is_definitive=not uncertain and conf >= 0.72,
            )
        )

    # 1. Numeric eGFR thresholds & ranges
    for m in re.finditer(r"\beGFR\s*(?:of\s*)?(\d+)\s*[-–to]+\s*(\d+)\s*(mL/min(?:/1\.73\s*m2)?)?", text, re.I):
        _add_cond("egfr", "between", f"{m.group(1)}-{m.group(2)}", "mL/min/1.73m2", default_role, "AND", root_gid)
    for m in re.finditer(r"\beGFR\s*(?:is\s*|of\s*)?(>=|<=|>|<|≥|≤|below|above|less than|greater than|under)\s*(\d+)", text, re.I):
        _add_cond("egfr", _normalize_op(m.group(1)), m.group(2), "mL/min/1.73m2", default_role, "AND", root_gid)

    # 2. Numeric uACR / ACR thresholds
    for m in re.finditer(r"\b(?:u?ACR|urinary albumin)\s*(?:of\s*|is\s*)?(>=|<=|>|<|≥|≤|above|below|under|more than|less than)\s*(\d+(?:\.\d+)?)\s*(mg/g|mg/mmol)?", text, re.I):
        unit = m.group(3) or ("mg/mmol" if float(m.group(2)) < 100 and "mmol" in text.lower() else "mg/g")
        logic = "OR" if or_gid else "AND"
        _add_cond("uacr", _normalize_op(m.group(1)), m.group(2), unit, default_role, logic, or_gid or root_gid)

    # 3. Potassium thresholds
    for m in re.finditer(r"\bpotassium\s*(?:concentration\s*)?(?:is\s*|of\s*|increases\s+to\s*)?(>=|<=|>|<|greater than|above)?\s*(\d+(?:\.\d+)?)\s*(mmol/l(?:itre)?)?", text, re.I):
        op = _normalize_op(m.group(1)) if m.group(1) else ">="
        role = "exclusion" if excl_gid or re.search(r"do not|stop", text, re.I) else default_role
        _add_cond("serum_potassium", op, m.group(2), "mmol/L", role, "AND", excl_gid or root_gid)

    # 4. Blood pressure / SBP targets
    for m in re.finditer(r"\b(?:SBP|systolic blood pressure)\s*(?:of\s*|below\s*|<\s*)?(<|<=|below)?\s*(\d{3})\s*mm\s*Hg", text, re.I):
        _add_cond("sbp", _normalize_op(m.group(1) or "<"), m.group(2), "mmHg", "context", "AND", root_gid)

    # 5. Categorical / Boolean clinical factors
    if re.search(r"\btype\s*2\s*diabetes|T2D\b", text, re.I):
        role = "exclusion" if re.search(r"without\s+(?:type\s*2\s*)?diabetes", text, re.I) else default_role
        logic = "OR" if or_gid and re.search(r"or\s+type\s*2\s*diabetes", text, re.I) else "AND"
        _add_cond("diabetes_type", "==" if role != "exclusion" else "!=", "T2D", None, role, logic, or_gid or root_gid)
    elif re.search(r"\bwithout\s+diabetes|without\s+DM\b", text, re.I):
        _add_cond("diabetes_type", "==", "none", None, default_role, "AND", root_gid)

    if re.search(r"\bpolycystic\s+kidney\s+disease|ADPKD\b", text, re.I):
        role = "exclusion" if re.search(r"exclud", text, re.I) else default_role
        _add_cond("adpkd", "==", "true", None, role, "NOT" if role == "exclusion" else "AND", excl_gid or root_gid)

    if re.search(r"\bkidney\s+transplant\b", text, re.I):
        role = "exclusion" if re.search(r"exclud|until", text, re.I) else default_role
        _add_cond("kidney_transplant", "==", "true", None, role, "NOT" if role == "exclusion" else "AND", excl_gid or root_gid)

    if re.search(r"\bpregnan", text, re.I):
        role = "exclusion" if re.search(r"nonpregnant|avoid|harmful", text, re.I) else default_role
        _add_cond("pregnancy", "==", "true", None, role, "NOT" if role == "exclusion" else "AND", excl_gid or root_gid)

    if re.search(r"\bheart\s+failure\b", text, re.I):
        _add_cond("heart_failure", "==", "true", None, default_role, "OR" if or_gid else "AND", or_gid or root_gid)

    if re.search(r"\bfrailty|falls\b", text, re.I):
        _add_cond("frailty", "==", "true", None, "context", "AND", root_gid, conf=0.78)

    return conditions, groups, factors


# ---------------------------------------------------------------------------
# Priority 2: Recommendation Extraction
# ---------------------------------------------------------------------------
def extract_recommendation_from_passage(
    passage: SourcePassageNode,
) -> tuple[Optional[RecommendationNode], Optional[InterventionNode], Optional[EvidenceNode]]:
    if passage.passage_type not in ("RECOMMENDATION", "EXCEPTION", "MONITORING"):
        return None, None, None

    text = passage.verbatim_text
    rec_id = passage.recommendation_id or f"REC_{passage.passage_id}"
    strength, certainty = _extract_strength_and_certainty(text)
    direction = _extract_direction(text)
    population = _extract_population(text)

    matched_int: Optional[InterventionNode] = None
    for pat, iid, cname, dclass, atype in INTERVENTION_PATTERNS:
        if pat.search(text):
            matched_int = InterventionNode(
                intervention_id=iid,
                canonical_name=cname,
                drug_class=dclass,
                action_type=atype,  # type: ignore[arg-type]
            )
            break

    action_type = matched_int.action_type if matched_int else "monitoring"
    action_summary = matched_int.canonical_name if matched_int else text[:120]

    # Confidence calibration (Priority 6)
    conf = 0.90 if passage.recommendation_id and matched_int else 0.72
    if passage.metadata.get("has_uncertainty"):
        conf = min(conf, 0.68)
    uncertain = conf < 0.72

    rec = RecommendationNode(
        rec_id=f"{passage.guideline_id}_{rec_id}".replace(" ", "_"),
        guideline_id=passage.guideline_id,
        action=action_summary,
        action_type=action_type,  # type: ignore[arg-type]
        direction=direction,  # type: ignore[arg-type]
        strength=strength,
        target_population=population,
        passage_id=passage.passage_id,
        sentence_ids=list(passage.sentence_ids),
        page_number=passage.page_number,
        source_ref=passage.source_ref,
        intervention_id=matched_int.intervention_id if matched_int else None,
        confidence=round(conf, 2),
        uncertain=uncertain,
    )

    ev = EvidenceNode(
        evidence_id=f"EV_{passage.passage_id}",
        certainty=certainty,  # type: ignore[arg-type]
        outcomes="CKD progression / cardiovascular risk",
        benefit_risk_summary=f"Extracted from {passage.source_ref}",
        passage_id=passage.passage_id,
        sentence_ids=list(passage.sentence_ids),
        page_number=passage.page_number,
        source_ref=passage.source_ref,
        confidence=round(conf, 2),
        uncertain=uncertain,
    )
    return rec, matched_int, ev


# ---------------------------------------------------------------------------
# Priority 3: Semantic Dependency Validation
# ---------------------------------------------------------------------------
def validate_dependencies(
    dependencies: list[SentenceDependency],
    sentences_by_id: dict[str, ClassifiedSentence],
) -> tuple[list[SentenceDependency], list[dict]]:
    """Semantically verify regex/proximity dependencies before allowing them into the KG."""
    valid: list[SentenceDependency] = []
    rejected: list[dict] = []

    for dep in dependencies:
        src = sentences_by_id.get(dep.source_sentence_id)
        tgt = sentences_by_id.get(dep.target_sentence_id)
        if not src or not tgt:
            rejected.append({"type": "dependency", "reason": "missing_sentence", "dep": dep.model_dump()})
            continue

        # Semantic compatibility checks
        if dep.relation_type == "MONITORING_FOR" and not re.search(
            r"\b(monitor|recheck|repeat|check|assess|follow|creatinine|potassium|egfr|uacr|ferritin)\b",
            src.text,
            re.I,
        ):
            rejected.append({"type": "dependency", "reason": "no_monitoring_semantics", "dep": dep.model_dump()})
            continue

        if dep.relation_type == "EXCEPTION_TO" and not re.search(
            r"\b(unless|except|withhold|reduce|avoid|reconsider|do not modify|exclud)\b",
            src.text,
            re.I,
        ):
            rejected.append({"type": "dependency", "reason": "no_exception_semantics", "dep": dep.model_dump()})
            continue

        # Calibrate uncertainty if cross-page or low confidence
        new_conf = dep.confidence
        if src.page_number != tgt.page_number and src.section_id != tgt.section_id:
            new_conf = min(new_conf, 0.62)

        dep_copy = dep.model_copy(update={"confidence": round(new_conf, 2), "uncertain": new_conf < 0.70})
        valid.append(dep_copy)

    return valid, rejected


# ---------------------------------------------------------------------------
# Priority 4: Provenance Validation
# ---------------------------------------------------------------------------
def validate_provenance(
    rec: Optional[RecommendationNode],
    conditions: list[ConditionNode],
    passage: SourcePassageNode,
) -> tuple[bool, list[ConditionNode], list[dict]]:
    """Verify every extracted claim has valid passage/page provenance and numeric/lexical support."""
    rejected: list[dict] = []
    text_lower = passage.verbatim_text.lower()

    if rec is not None:
        if not rec.passage_id or rec.page_number <= 0 or not rec.source_ref:
            rejected.append({"type": "recommendation", "reason": "missing_provenance", "rec_id": rec.rec_id})
            rec = None

    valid_conds: list[ConditionNode] = []
    for c in conditions:
        if not c.passage_id or c.page_number <= 0 or not c.source_ref:
            rejected.append({"type": "condition", "reason": "missing_provenance", "cond_id": c.cond_id})
            continue
        # Verify numeric value or attribute token appears in verbatim passage text
        val_tokens = [tok for tok in re.split(r"[-–]", c.value) if tok]
        supported = all(tok.lower() in text_lower for tok in val_tokens) or c.value.lower() in ("true", "none", "t2d")
        if not supported:
            rejected.append({"type": "condition", "reason": "value_not_in_source_text", "cond_id": c.cond_id, "value": c.value})
            continue
        valid_conds.append(c)

    return rec is not None, valid_conds, rejected


# ---------------------------------------------------------------------------
# End-to-End Phase 2 Extractor
# ---------------------------------------------------------------------------
def extract_knowledge_bundle(
    passages: list[SourcePassageNode],
    sentences: list[ClassifiedSentence],
    dependencies: list[SentenceDependency],
    use_llm: bool = False,
    llm_extractor: Optional[Callable[[SourcePassageNode], dict]] = None,
) -> ExtractedKnowledgeBundle:
    """Run Priorities 1-6 over chunked passages and produce a validated ExtractedKnowledgeBundle."""
    sentences_by_id = {s.sentence_id: s for s in sentences}
    valid_deps, dep_rejects = validate_dependencies(dependencies, sentences_by_id)

    bundle = ExtractedKnowledgeBundle(
        validated_dependencies=valid_deps,
        rejected_items=list(dep_rejects),
    )
    factors_map: dict[str, PatientFactorNode] = {}
    interventions_map: dict[str, InterventionNode] = {}
    seen_rec_ids: set[str] = set()

    for p in passages:
        # Skip child sub-chunks when parent already holds complete recommendation context
        if p.parent_passage_id is not None:
            continue

        rec, intervention, ev = extract_recommendation_from_passage(p)
        if rec is None:
            continue

        conds, groups, p_factors = extract_conditions_from_text(
            text=p.verbatim_text,
            rec_id=rec.rec_id,
            passage_id=p.passage_id,
            sentence_ids=p.sentence_ids,
            page_number=p.page_number,
            source_ref=p.source_ref,
        )

        # Optional LLM fallback for passages with zero deterministic conditions
        if use_llm and llm_extractor is not None and not conds:
            llm_out = llm_extractor(p)
            for lc in llm_out.get("conditions", []):
                conds.append(ConditionNode(**lc))

        rec_ok, valid_conds, prov_rejects = validate_provenance(rec, conds, p)
        bundle.rejected_items.extend(prov_rejects)
        if not rec_ok:
            continue

        if rec.rec_id in seen_rec_ids:
            rec.rec_id = f"{rec.rec_id}_{p.passage_id}"
        seen_rec_ids.add(rec.rec_id)

        # Priority 6: Calibrate uncertainty if no conditions extracted for conditional recommendation
        if rec.direction == "conditional" and not valid_conds:
            rec.uncertain = True
            rec.confidence = min(rec.confidence, 0.65)

        bundle.recommendations.append(rec)
        bundle.conditions.extend(valid_conds)
        bundle.condition_groups.extend(groups)
        if ev is not None:
            bundle.evidences.append(ev)
        if intervention is not None:
            interventions_map[intervention.intervention_id] = intervention
        factors_map.update(p_factors)

    bundle.patient_factors = list(factors_map.values())
    bundle.interventions = list(interventions_map.values())
    return bundle


def run_phase2_extraction() -> ExtractedKnowledgeBundle:
    passages = [SourcePassageNode(**json.loads(l)) for l in PASSAGES_PATH.open("r", encoding="utf-8") if l.strip()]
    sentences = [ClassifiedSentence(**json.loads(l)) for l in SENTENCES_PATH.open("r", encoding="utf-8") if l.strip()]
    deps = [SentenceDependency(**json.loads(l)) for l in DEPS_PATH.open("r", encoding="utf-8") if l.strip()]

    bundle = extract_knowledge_bundle(passages, sentences, deps)
    BUNDLE_PATH.write_text(bundle.model_dump_json(indent=2), encoding="utf-8")
    print(
        f"[extract] {len(bundle.recommendations)} recs, {len(bundle.conditions)} conditions, "
        f"{len(bundle.patient_factors)} factors, {len(bundle.interventions)} interventions, "
        f"{len(bundle.rejected_items)} rejected -> {BUNDLE_PATH}"
    )
    return bundle


if __name__ == "__main__":
    run_phase2_extraction()
