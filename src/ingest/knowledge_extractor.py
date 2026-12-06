from __future__ import annotations

import re
from typing import Optional

from src.kg.schema import (
    ClassifiedSentence,
    ConditionGroup,
    ConditionNode,
    EvidenceNode,
    InterventionNode,
    PatientFactorCategory,
    PatientFactorNode,
    RecommendationNode,
    SentenceDependency,
    SourcePassageNode,
)
from src.kg.provenance import condition_source_support_failure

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
    "reliable_contraception": ("reliable_contraception", PatientFactorCategory.DEMOGRAPHIC, "boolean", None),
    "dialysis": ("dialysis", PatientFactorCategory.SETTING, "boolean", None),
    "kidney_transplant": ("kidney_transplant", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "adpkd": ("ADPKD", PatientFactorCategory.DISEASE, "boolean", None),
    "active_foot_disease": ("active_foot_disease", PatientFactorCategory.SYMPTOM, "boolean", None),
    "frailty": ("frailty", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "currently_on_sglt2i": ("currently_on_sglt2i", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "volume_depletion": ("volume_depletion", PatientFactorCategory.SIGN, "boolean", None),
    "fasting_or_ketogenic_diet": ("fasting_or_ketogenic_diet", PatientFactorCategory.SETTING, "boolean", None),
    "5_year_kfre": ("5_year_KFRE", PatientFactorCategory.LAB, "numeric", "%"),
    "dipstick_type": ("dipstick_type", PatientFactorCategory.SETTING, "categorical", None),
    "established_cvd": ("established_cvd", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "muscle_mass_extremes": ("muscle_mass_extremes", PatientFactorCategory.SIGN, "boolean", None),
    "current_glucose_meds": ("current_glucose_meds", PatientFactorCategory.COMORBIDITY, "categorical", None),
    "concurrent_rasi": ("concurrent_rasi", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "modifiable_hyperkalemia": ("modifiable_hyperkalemia", PatientFactorCategory.COMORBIDITY, "boolean", None),
    "rapid_progression": ("rapid_progression", PatientFactorCategory.SIGN, "boolean", None),
}

# Canonical Interventions: (regex, intervention_id, canonical_name, drug_class, action_type)
INTERVENTION_PATTERNS: list[tuple[re.Pattern[str], str, str, Optional[str], str]] = [
    (re.compile(r"\b(sglt[-– ]?2|sglt2i|sodium[-– ]glucose\s+co[-–]?transporter[- ]?2|dapagliflozin|empagliflozin|canagliflozin)\b", re.I), "INT_SGLT2I", "SGLT2 inhibitor", "SGLT2i", "drug"),
    (re.compile(r"\b(finerenone|nonsteroidal\s+(?:mra|mineralocorticoid))\b", re.I), "INT_NSMRA", "Finerenone (ns-MRA)", "ns-MRA", "drug"),
    (re.compile(r"\b(ace\s+inhibitor|acei|arb|angiotensin[- ]receptor\s+blocker|renin[-–]angiotensin|rasi)\b", re.I), "INT_RASI", "RAS inhibitor (ACEi/ARB)", "RASi", "drug"),
    (re.compile(r"\b(glp[- ]?1\s*(?:ra|receptor\s+agonist)|glucagon-like\s+peptide\s+1|semaglutide|liraglutide|dulaglutide)\b", re.I), "INT_GLP1", "GLP-1 receptor agonist", "GLP-1 RA", "drug"),
    (re.compile(r"\b(statin|atorvastatin|ezetimibe)\b", re.I), "INT_STATIN", "Statin", "Statin", "drug"),
    (re.compile(r"\b(aspirin|antiplatelet)\b", re.I), "INT_ANTIPLATELET", "Low-dose aspirin / antiplatelet", "Antiplatelet", "drug"),
    (re.compile(r"\b(esa|erythropoietic\s+stimulating)\b", re.I), "INT_ESA", "ESA therapy", "ESA", "drug"),
    (re.compile(r"\b(refer(?:ral|red)?\s+.*nephrolog|nephrology\s+(?:assessment|referral)|5-year\s+kidney\s+failure\s+risk)\b", re.I), "INT_REFERRAL", "Nephrology referral", None, "referral"),
    (re.compile(r"\b(blood\s+pressure|systolic\s+blood\s+pressure|sbp)\b", re.I), "INT_BP_TARGET", "Blood pressure management", None, "monitoring"),
    (re.compile(r"\b(protein\s+intake|low-protein\s+diet)\b", re.I), "INT_PROTEIN", "Dietary protein target", None, "lifestyle"),
    (re.compile(r"\b(reagent\s+strips?|dipstick|spot\s+(?:urine\s+)?(?:u?acr|albumin)|albuminuria\s+screening|identify\s+proteinuria)\b", re.I), "INT_PROTEINURIA_TEST", "Albuminuria / dipstick testing", None, "diagnostic"),
    (re.compile(r"\b(cystatin\s*c|egfrcr[-–]?cys|reference\s+standard\s+measure|extremes\s+of\s+muscle\s+mass|interpret\s+egfrcreatinine)\b", re.I), "INT_GFR_ASSESSMENT", "GFR estimation / cystatin C", None, "diagnostic"),
    (re.compile(r"\b(frequency\s+of\s+monitoring|times\s+per\s+year|7[-–]14\s+days)\b", re.I), "INT_MONITOR_FREQ", "CKD monitoring frequency", None, "monitoring"),
    (re.compile(r"\b(monitor(?:ing)?|recheck|repeat\s+these\s+measurements|assess\s+kidney\s+function)\b", re.I), "INT_MONITOR", "Clinical / lab monitoring", None, "monitoring"),
]

_OP_MAP = {
    ">=": ">=",
    "≥": ">=",
    "$": ">=",
    "‡": ">=",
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


def _extract_strength_and_certainty(text: str) -> tuple[str, str, str]:
    m_grade = re.search(r"\b([12][A-D])\b", text)
    if m_grade:
        code = m_grade.group(1)
        lvl = "Strong" if code[0] == "1" else "Weak/Conditional"
        cert = {"A": "High", "B": "Moderate", "C": "Low", "D": "Very Low"}[code[1]]
        s_level = "strong" if code[0] == "1" else "conditional"
        return f"{lvl} ({code})", cert, s_level
    m_ada = re.search(r"\b([A-C])\s*$", text.strip())
    if m_ada:
        cert = {"A": "High", "B": "Moderate", "C": "Low"}[m_ada.group(1)]
        s_level = "strong" if m_ada.group(1) == "A" else "conditional"
        return f"ADA Grade {m_ada.group(1)}", cert, s_level
    if re.search(r"\bPractice\s+Point\b", text, re.I):
        return "Practice Point", "Ungraded", "practice_point"
    if re.search(r"\b(we recommend|is recommended|offer|do not offer)\b", text, re.I):
        return "Strong", "Ungraded", "strong"
    if re.search(r"\b(we suggest|consider)\b", text, re.I):
        return "Conditional", "Ungraded", "conditional"
    return "Unspecified", "Ungraded", "unknown"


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

    seen_cond_keys: set[tuple[str, str, str, str]] = set()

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
        cname, cat, vtype, def_unit = FACTOR_CATALOG[fkey]
        fid = f"FACTOR_{fkey}"
        dedup_key = (fid, op, val.lower(), role)
        if dedup_key in seen_cond_keys:
            return
        seen_cond_keys.add(dedup_key)
        c_idx += 1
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
    for m in re.finditer(r"\beGFR\s*(?:is\s*|of\s*|persistently\s*)?(>=|<=|>|<|≥|≤|\$|‡|below|above|less than|greater than|under)\s*(\d+)", text, re.I):
        _add_cond("egfr", _normalize_op(m.group(1)), m.group(2), "mL/min/1.73m2", default_role, "AND", root_gid)

    # 2. Numeric uACR / ACR thresholds
    for m in re.finditer(r"\b(?:u?ACR|urinary albumin)\s*(?:of\s*|is\s*)?(>=|<=|>|<|≥|≤|\$|‡|above|below|under|more than|less than)\s*(\d+(?:\.\d+)?)\s*(mg/g|mg/mmol)?", text, re.I):
        unit = m.group(3) or ("mg/mmol" if float(m.group(2)) < 100 and "mmol" in text.lower() else "mg/g")
        logic = "OR" if or_gid else "AND"
        _add_cond("uacr", _normalize_op(m.group(1)), m.group(2), unit, default_role, logic, or_gid or root_gid)

    # 3. Potassium thresholds
    for m in re.finditer(r"\bpotassium\s*(?:concentration\s*)?(?:is\s*|of\s*|increases\s+to\s*)?(>=|<=|>|<|greater than|above)?\s*(\d+(?:\.\d+)?)\s*(mmol/l(?:itre)?)?", text, re.I):
        op = _normalize_op(m.group(1)) if m.group(1) else ">="
        role = "exclusion" if excl_gid or re.search(r"do not|stop", text, re.I) else default_role
        _add_cond("serum_potassium", op, m.group(2), "mmol/L", role, "AND", excl_gid or root_gid)

    # 4. Blood pressure / SBP targets
    for m in re.finditer(r"\b(?:SBP|systolic blood pressure(?:\s*\(SBP\))?)\s*(?:of\s*|below\s*|<\s*)?(<|<=|below)?\s*(\d{3})\s*mm\s*Hg", text, re.I):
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

    if re.search(r"\bfrailty|falls|metabolically\s+unstable|sarcopenia\b", text, re.I):
        _add_cond("frailty", "==", "true", None, "context", "AND", root_gid, conf=0.82)

    # 6. Additional prose clinical applicability & context rules
    if re.search(r"\baged\s*(?:>=|≥|\$|‡)\s*50\b|\b50\s+years\s+or\s+older\b", text, re.I):
        _add_cond("age", ">=", "50", "years", default_role, "AND", root_gid)
    elif re.search(r"\baged\s+18\s*[-–]\s*49\b", text, re.I):
        _add_cond("age", "between", "18-49", "years", default_role, "AND", root_gid)

    if re.search(r"\bnot\s+treated\s+with\s+chronic\s+dialysis|non[-–]dialysis|until\s+the\s+need\s+for\s+dialysis\b", text, re.I):
        _add_cond("dialysis", "==", "true", None, "exclusion", "NOT", excl_gid or root_gid)
    elif re.search(r"\bon\s+dialysis\b", text, re.I):
        _add_cond("dialysis", "==", "true", None, default_role, "AND", root_gid)

    if re.search(r"\bactive\s+foot\s+disease\b|\bfoot\s+complications\b", text, re.I):
        _add_cond("active_foot_disease", "==", "true", None, "exclusion", "NOT", excl_gid or root_gid)

    if re.search(r"\breliable\s+contraception\b", text, re.I):
        _add_cond("reliable_contraception", "==", "true", None, default_role, "AND", root_gid)

    if re.search(r"\badd-?on\s+to\s+[^.]{0,120}sglt[- ]?2\b|\bcontinued\s+until\b|\balready\s+(?:on|taking)\s+(?:an\s+)?sglt[- ]?2\b", text, re.I):
        _add_cond("currently_on_sglt2i", "==", "true", None, default_role, "AND", root_gid)

    if re.search(r"\bvolume\s+depletion\b", text, re.I):
        _add_cond("volume_depletion", "==", "true", None, "exclusion", "NOT", excl_gid or root_gid)

    if re.search(r"\bketogenic\s+diet\b|\bintermittently\s+fast\b|\bRamadan\b", text, re.I):
        _add_cond("fasting_or_ketogenic_diet", "==", "true", None, "context", "AND", root_gid)

    if re.search(r"\b5-year\s+kidney\s+failure\s+risk\b", text, re.I):
        _add_cond("5_year_kfre", ">=", "3", "%", "context", "AND", root_gid)

    if re.search(r"\breagent\s+strips?\b|\bdipstick\b", text, re.I):
        _add_cond("dipstick_type", "==", "ACR_specific", None, "context", "AND", root_gid)

    if re.search(r"\bestablished\s+ischemic\s+cardiovascular\s+disease\b|\bsecondary\s+prevention\b", text, re.I):
        _add_cond("established_cvd", "==", "true", None, default_role, "AND", root_gid)

    if re.search(r"\bextremes\s+of\s+muscle\s+mass\b|\beGFRcr\s+is\s+less\s+accurate\b", text, re.I):
        _add_cond("muscle_mass_extremes", "==", "true", None, default_role, "AND", root_gid)

    if re.search(r"\bother\s+factors\s+that\s+promote\s+hyperkalaemia\b", text, re.I):
        _add_cond("modifiable_hyperkalemia", "==", "true", None, default_role, "AND", root_gid)

    if re.search(r"\bsulphonylurea|\bsulfonylurea|\binsulin\b", text, re.I):
        _add_cond("current_glucose_meds", "==", "SU_or_insulin", None, default_role, "AND", root_gid)

    if re.search(r"\brapidly\s+(?:progressing|decreasing\s+egfr)|accelerated\s+progression\b", text, re.I):
        _add_cond("rapid_progression", "==", "true", None, "context", "AND", root_gid)

    return conditions, groups, factors


# ---------------------------------------------------------------------------
# Priority 2: Recommendation Extraction
# ---------------------------------------------------------------------------
def extract_recommendation_from_passage(
    passage: SourcePassageNode,
    allow_actionable: bool = False,
) -> tuple[Optional[RecommendationNode], Optional[InterventionNode], Optional[EvidenceNode]]:
    if not allow_actionable and passage.passage_type not in ("RECOMMENDATION", "EXCEPTION", "MONITORING"):
        return None, None, None

    text = passage.verbatim_text
    # For very long combined/rationale passages starting with an explicit rule, extract subject from leading window
    rule_window = text[:900] if len(text) > 1800 else text
    rec_id = passage.recommendation_id or f"REC_{passage.passage_id}"
    strength, certainty, strength_level = _extract_strength_and_certainty(rule_window)
    direction = _extract_direction(rule_window)
    population = _extract_population(rule_window)

    matched_int: Optional[InterventionNode] = None
    best_pos: Optional[int] = None
    for pat, iid, cname, dclass, atype in INTERVENTION_PATTERNS:
        m = pat.search(rule_window)
        if m and (best_pos is None or m.start() < best_pos):
            best_pos = m.start()
            matched_int = InterventionNode(
                intervention_id=iid,
                canonical_name=cname,
                drug_class=dclass,
                action_type=atype,  # type: ignore[arg-type]
            )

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
        strength_level=strength_level,  # type: ignore[arg-type]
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
        support_failure = condition_source_support_failure(
            c.model_dump(),
            source_text=text_lower,
            require_source_link=False,
        )
        if support_failure:
            rejected.append({
                "type": "condition",
                "reason": support_failure,
                "cond_id": c.cond_id,
                "value": c.value,
            })
            continue
        valid_conds.append(c)

    return rec is not None, valid_conds, rejected
