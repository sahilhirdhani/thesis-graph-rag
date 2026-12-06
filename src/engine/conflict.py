from __future__ import annotations

import re
from itertools import product
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field

from src.kg.schema import PatientStateValue
from src.kg.provenance import condition_source_support_failure


class PatientProfile(BaseModel):
    """Three-valued patient state: known, unknown, or conflicting."""

    known: dict[str, Any] = Field(default_factory=dict)
    unknown: set[str] = Field(default_factory=set)
    conflicting: dict[str, list[Any]] = Field(default_factory=dict)

    def state_of(self, factor_key: str) -> PatientStateValue:
        k = _canonical_factor(factor_key)
        if k in self.conflicting:
            return PatientStateValue.CONFLICTING
        if k in self.known:
            return PatientStateValue.KNOWN
        return PatientStateValue.UNKNOWN

    def get_value(self, factor_key: str) -> Any:
        k = _canonical_factor(factor_key)
        return self.known.get(k)

    def with_update(self, factor_key: str, value: Any) -> "PatientProfile":
        k = _canonical_factor(factor_key)
        new_known = dict(self.known)
        new_known[k] = value
        new_unknown = set(self.unknown) - {k}
        new_conflicting = {ck: cv for ck, cv in self.conflicting.items() if ck != k}
        return PatientProfile(known=new_known, unknown=new_unknown, conflicting=new_conflicting)


def _to_float(val: Any) -> Optional[float]:
    if isinstance(val, (int, float)):
        return float(val)
    if isinstance(val, str):
        m = re.search(r"-?\d+(?:\.\d+)?", val)
        return float(m.group(0)) if m else None
    return None


def normalize_boolean_value(value: Any) -> Optional[str]:
    """Canonicalize explicit boolean-like values without guessing on ambiguous text."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)) and value in (0, 1):
        return "true" if value == 1 else "false"
    marker = str(value).strip().lower()
    if marker in {"yes", "y", "true", "present", "positive", "active", "1"}:
        return "true"
    if marker in {"no", "n", "false", "absent", "negative", "inactive", "0"}:
        return "false"
    return None


def _numeric_values(value: Any) -> list[float]:
    return [float(part) for part in re.findall(r"(?<!\d)-?\d+(?:\.\d+)?", str(value))]


def _canonical_factor(factor: Any) -> str:
    key = str(factor or "").lower().replace("factor_", "").replace("-", "_").strip()
    aliases = {
        "acr": "uacr",
        "egfr_cr": "egfr",
        "diabetes_status": "diabetes_type",
    }
    return aliases.get(key, key)


def _canonical_condition_value(value: Any, factor: str, unit: Any = None) -> str:
    boolean_value = normalize_boolean_value(value)
    if boolean_value is not None:
        return boolean_value
    text = str(value).strip()
    numeric_match = re.fullmatch(
        r"(-?\d+(?:\.\d+)?(?:\s*[-–]\s*-?\d+(?:\.\d+)?)?)(?:\s*([a-zA-Z/%0-9.^-]+))?",
        text,
    )
    if numeric_match:
        numeric = _numeric_values(numeric_match.group(1))
        normalized = [format(number, ".12g") for number in numeric]
        normalized_unit = str(unit or numeric_match.group(2) or "").strip().lower().replace(" ", "")
        if factor == "uacr" and normalized_unit in {"mg/g", "mgg-1"}:
            numeric = [number / 8.84 for number in numeric]
            normalized = [format(number, ".12g") for number in numeric]
            normalized_unit = "mg/mmol"
        return ",".join(normalized) + (f" {normalized_unit}" if normalized_unit else "")
    return str(value or "").strip().lower()


def evaluate_condition(
    cond: dict[str, Any],
    profile: PatientProfile,
) -> Literal["SATISFIED", "VIOLATED", "UNKNOWN"]:
    """Evaluate a single Condition dict under 3-valued patient logic."""
    fkey = _canonical_factor(cond.get("factor_id") or cond.get("attribute"))
    if not fkey or profile.state_of(fkey) != PatientStateValue.KNOWN:
        return "UNKNOWN"

    pval = profile.get_value(fkey)
    op = cond.get("operator", "==")
    target_raw = cond.get("normalized_value") or cond.get("value") or ""

    if op == "between":
        parts = _numeric_values(target_raw)
        pnum = _to_float(pval)
        if pnum is not None and len(parts) == 2:
            return "SATISFIED" if parts[0] <= pnum <= parts[1] else "VIOLATED"
        return "UNKNOWN"

    if op in (">=", "<=", ">", "<"):
        pnum = _to_float(pval)
        tnum = _to_float(target_raw)
        if pnum is None or tnum is None:
            return "UNKNOWN"
        checks = {
            ">=": pnum >= tnum,
            "<=": pnum <= tnum,
            ">": pnum > tnum,
            "<": pnum < tnum,
        }
        return "SATISFIED" if checks[op] else "VIOLATED"

    # Equality / inequality for booleans and categoricals
    p_bool = normalize_boolean_value(pval)
    t_bool = normalize_boolean_value(target_raw)
    p_str = p_bool if p_bool is not None else str(pval).strip().lower()
    t_str = t_bool if t_bool is not None else str(target_raw).strip().lower()
    if op == "==":
        return "SATISFIED" if p_str == t_str else "VIOLATED"
    if op == "!=":
        return "SATISFIED" if p_str != t_str else "VIOLATED"
    return "UNKNOWN"


def is_patient_fact_condition(cond: dict[str, Any]) -> bool:
    """Return whether a KG condition constrains patient applicability rather than stating an outcome target."""
    if cond.get("role") != "context" or cond.get("operator") not in {">", ">=", "<", "<=", "between"}:
        return True
    raw_value = str(cond.get("normalized_value") or cond.get("value") or "")
    return not bool(re.fullmatch(r"\s*-?\d+(?:\.\d+)?(?:\s*[-–]\s*-?\d+(?:\.\d+)?)?\s*", raw_value))


def evaluate_recommendation(
    conditions: list[dict[str, Any]],
    profile: PatientProfile,
) -> Literal["APPLICABLE", "NOT_APPLICABLE", "INDETERMINATE"]:
    """Evaluate recommendation conditions using their KG logic groups and three-valued logic."""
    if not conditions:
        return "APPLICABLE"

    def combine(
        values: list[Literal["SATISFIED", "VIOLATED", "UNKNOWN"]],
        operator: str,
    ) -> Literal["SATISFIED", "VIOLATED", "UNKNOWN"]:
        if not values:
            return "SATISFIED"
        if operator == "OR":
            if "SATISFIED" in values:
                return "SATISFIED"
            return "VIOLATED" if all(value == "VIOLATED" for value in values) else "UNKNOWN"
        if operator == "NOT":
            value = "VIOLATED" if "VIOLATED" in values else (
                "SATISFIED" if all(item == "SATISFIED" for item in values) else "UNKNOWN"
            )
            return {"SATISFIED": "VIOLATED", "VIOLATED": "SATISFIED", "UNKNOWN": "UNKNOWN"}[value]
        if "VIOLATED" in values:
            return "VIOLATED"
        return "SATISFIED" if all(value == "SATISFIED" for value in values) else "UNKNOWN"

    grouped: dict[str, list[dict[str, Any]]] = {}
    parent_by_group: dict[str, Optional[str]] = {}
    operator_by_group: dict[str, str] = {}
    condition_groups: dict[str, str] = {}
    for index, condition in enumerate(conditions):
        if condition.get("role") == "context" or not is_patient_fact_condition(condition):
            continue
        group_id = str(condition.get("group_id") or f"__condition_{index}")
        parent_id = condition.get("parent_group_id") or None
        operator = str(condition.get("logic_group") or "AND").upper()
        operator = operator if operator in {"AND", "OR", "NOT"} else "AND"
        if group_id in condition_groups and (
            parent_by_group[group_id] != parent_id or operator_by_group[group_id] != operator
        ):
            return "INDETERMINATE"
        condition_groups[group_id] = group_id
        grouped.setdefault(group_id, []).append(condition)
        parent_by_group[group_id] = parent_id
        operator_by_group[group_id] = operator

    # Parent groups can be logical containers with no direct condition rows.
    for parent_id in [parent for parent in parent_by_group.values() if parent is not None]:
        if parent_id not in grouped:
            grouped[parent_id] = []
            parent_by_group[parent_id] = None
            operator_by_group[parent_id] = "AND"

    children: dict[Optional[str], list[str]] = {}
    for group_id, parent_id in parent_by_group.items():
        children.setdefault(parent_id, []).append(group_id)

    def evaluate_group(group_id: str) -> Literal["SATISFIED", "VIOLATED", "UNKNOWN"]:
        values: list[Literal["SATISFIED", "VIOLATED", "UNKNOWN"]] = []
        for condition in grouped[group_id]:
            result = evaluate_condition(condition, profile)
            if condition.get("role") == "exclusion":
                result = combine([result], "NOT")
            values.append(result)
        values.extend(evaluate_group(child_id) for child_id in children.get(group_id, []))
        return combine(values, operator_by_group[group_id])

    root_groups = children.get(None, [])
    if grouped and not root_groups:
        return "INDETERMINATE"
    try:
        result = combine([evaluate_group(group_id) for group_id in root_groups], "AND")
    except RecursionError:
        return "INDETERMINATE"
    if result == "VIOLATED":
        return "NOT_APPLICABLE"
    if result == "UNKNOWN":
        return "INDETERMINATE"
    return "APPLICABLE"


class ConflictResult(BaseModel):
    disagreement_type: Literal[
        "No conflict",
        "Applicability difference",
        "Evidence difference",
        "Context difference",
        "Temporal difference",
        "Genuine disagreement",
        "ABSTAIN",
    ]
    differentiating_conditions: list[dict[str, Any]] = Field(default_factory=list)
    differentiating_factors: list[str] = Field(default_factory=list)
    explanation: str
    recommendation_ids: list[str] = Field(default_factory=list)
    condition_ids: list[str] = Field(default_factory=list)
    guideline_versions: dict[str, str] = Field(default_factory=dict)
    passage_ids: list[str] = Field(default_factory=list)
    source_refs: list[str] = Field(default_factory=list)
    condition_links: list[dict[str, str]] = Field(default_factory=list)
    abstain_reason: Optional[str] = None


def _condition_signature(condition: dict[str, Any]) -> tuple[str, str, str, str]:
    factor = _canonical_factor(condition.get("factor_id") or condition.get("attribute"))
    operator = str(condition.get("operator") or "==").lower()
    value = condition.get("normalized_value") or condition.get("value") or ""
    unit = condition.get("normalized_unit") or condition.get("unit")
    text = str(value).strip()
    numeric_pattern = r"-?\d+(?:\.\d+)?(?:\s*[-–]\s*-?\d+(?:\.\d+)?)?(?:\s*[a-zA-Z%/0-9.^-]+)?"
    if operator in {">", ">=", "<", "<=", "between"} and re.fullmatch(numeric_pattern, text):
        canonical_value = _canonical_condition_value(text, factor, unit)
    elif operator in {"==", "!="}:
        canonical_value = _canonical_condition_value(text, factor, unit)
    else:
        canonical_value = text.lower()
    return factor, operator, canonical_value, str(condition.get("role") or "inclusion").lower()


def _evidence_grade(value: Any) -> Optional[int]:
    return {
        "very low": 1,
        "low": 2,
        "moderate": 3,
        "high": 4,
    }.get(str(value or "").strip().lower())


def _opposing_directions(rec_a: dict[str, Any], rec_b: dict[str, Any]) -> bool:
    directions = {str(rec_a.get("direction", "")).lower(), str(rec_b.get("direction", "")).lower()}
    return directions == {"recommend", "against"}


def _eligibility_overlap(
    conds_a: list[dict[str, Any]],
    conds_b: list[dict[str, Any]],
) -> Optional[bool]:
    """Return whether both rules can apply in the finite threshold partitions, or None if too complex."""
    eligible_a = [condition for condition in conds_a if condition.get("role") != "context"]
    eligible_b = [condition for condition in conds_b if condition.get("role") != "context"]
    all_conditions = eligible_a + eligible_b
    factors = sorted({_canonical_factor(c.get("factor_id") or c.get("attribute")) for c in all_conditions} - {""})

    domains: dict[str, list[Any]] = {}
    for factor in factors:
        factor_conditions = [
            condition for condition in all_conditions
            if _canonical_factor(condition.get("factor_id") or condition.get("attribute")) == factor
        ]
        numeric = any(
            condition.get("operator") in {">", ">=", "<", "<=", "between"}
            for condition in factor_conditions
        )
        if numeric:
            boundaries: set[float] = set()
            precision = 0
            for condition in factor_conditions:
                raw = condition.get("normalized_value") or condition.get("value") or ""
                values = _numeric_values(raw)
                boundaries.update(values)
                for part in re.findall(r"-?\d+(?:\.\d+)?", str(raw)):
                    precision = max(precision, len(part.partition(".")[2]))
            step = 10 ** -precision if precision else 1.0
            candidates = set(boundaries)
            for boundary in boundaries:
                candidates.update((boundary - step, boundary + step))
            ordered = sorted(boundaries)
            candidates.update((left + right) / 2 for left, right in zip(ordered, ordered[1:]))
            domains[factor] = sorted(candidates)
        else:
            values = {
                normalize_boolean_value(condition.get("normalized_value") or condition.get("value"))
                or str(condition.get("normalized_value") or condition.get("value") or "").strip()
                for condition in factor_conditions
            }
            if values <= {"true", "false"}:
                values.update({"true", "false"})
            else:
                values.add("__other__")
            domains[factor] = sorted(values)

    combinations = 1
    for values in domains.values():
        combinations *= max(1, len(values))
        if combinations > 4096:
            return None

    assignments = product(*(domains[factor] for factor in factors)) if factors else [()]
    for values in assignments:
        profile = PatientProfile(known=dict(zip(factors, values)))
        if (
            evaluate_recommendation(eligible_a, profile) == "APPLICABLE"
            and evaluate_recommendation(eligible_b, profile) == "APPLICABLE"
        ):
            return True
    return False


def _conflict_provenance(
    rec_a: dict[str, Any],
    conds_a: list[dict[str, Any]],
    guid_a: dict[str, Any],
    rec_b: dict[str, Any],
    conds_b: list[dict[str, Any]],
    guid_b: dict[str, Any],
) -> dict[str, Any]:
    conditions = conds_a + conds_b
    recs = (rec_a, rec_b)
    condition_links = []
    for recommendation, recommendation_conditions, guideline in (
        (rec_a, conds_a, guid_a),
        (rec_b, conds_b, guid_b),
    ):
        for condition in recommendation_conditions:
            condition_links.append({
                "recommendation_id": str(recommendation.get("rec_id") or ""),
                "condition_id": str(condition.get("cond_id") or ""),
                "guideline_id": str(guideline.get("guideline_id") or ""),
                "guideline_version": str(guideline.get("version") or ""),
                "passage_id": str(condition.get("passage_id") or ""),
                "source_ref": str(condition.get("source_ref") or ""),
            })
    return {
        "recommendation_ids": [str(rec.get("rec_id")) for rec in recs if rec.get("rec_id")],
        "condition_ids": list(dict.fromkeys(
            str(condition.get("cond_id")) for condition in conditions if condition.get("cond_id")
        )),
        "guideline_versions": {
            str(guideline["guideline_id"]): str(guideline.get("version") or "")
            for guideline in (guid_a, guid_b)
            if guideline.get("guideline_id")
        },
        "passage_ids": list(dict.fromkeys(
            str(value) for value in [
                rec_a.get("passage_id"),
                *[condition.get("passage_id") for condition in conds_a],
                rec_b.get("passage_id"),
                *[condition.get("passage_id") for condition in conds_b],
            ] if value
        )),
        "source_refs": list(dict.fromkeys(
            str(value) for value in [
                rec_a.get("source_ref"),
                *[condition.get("source_ref") for condition in conds_a],
                rec_b.get("source_ref"),
                *[condition.get("source_ref") for condition in conds_b],
            ] if value
        )),
        "condition_links": condition_links,
    }


def _condition_has_source_support(condition: dict[str, Any]) -> bool:
    return condition_source_support_failure(condition) is None


def classify_disagreement(
    rec_a: dict[str, Any],
    conds_a: list[dict[str, Any]],
    guid_a: dict[str, Any],
    ev_a: Optional[dict[str, Any]],
    rec_b: dict[str, Any],
    conds_b: list[dict[str, Any]],
    guid_b: dict[str, Any],
    ev_b: Optional[dict[str, Any]],
    supersedes_edge: bool = False,
) -> ConflictResult:
    """Classify a recommendation pair and retain source/version dependencies for invalidation."""
    provenance = _conflict_provenance(rec_a, conds_a, guid_a, rec_b, conds_b, guid_b)
    if not rec_a.get("passage_id") or not rec_b.get("passage_id"):
        return ConflictResult(
            disagreement_type="ABSTAIN",
            explanation="Insufficient source passage grounding for one or both recommendations.",
            abstain_reason="recommendation_passage_missing",
            **provenance,
        )

    if supersedes_edge:
        return ConflictResult(
            disagreement_type="Temporal difference",
            explanation=f"{guid_a.get('guideline_id')} and {guid_b.get('guideline_id')} are linked by an explicit supersession relation.",
            **provenance,
        )

    elig_a = [c for c in conds_a if c.get("role") != "context"]
    elig_b = [c for c in conds_b if c.get("role") != "context"]
    sig_a = {_condition_signature(condition) for condition in elig_a}
    sig_b = {_condition_signature(condition) for condition in elig_b}
    diff_sigs = sig_a ^ sig_b
    diff_conds = [c for c in (elig_a + elig_b) if _condition_signature(c) in diff_sigs]
    diff_factors = sorted({_canonical_factor(c.get("factor_id") or c.get("attribute")) for c in diff_conds} - {""})

    ctx_a = [c for c in conds_a if c.get("role") == "context"]
    ctx_b = [c for c in conds_b if c.get("role") == "context"]
    ctx_sig_a = {_condition_signature(condition) for condition in ctx_a}
    ctx_sig_b = {_condition_signature(condition) for condition in ctx_b}
    ctx_diff_sigs = ctx_sig_a ^ ctx_sig_b
    ctx_diff = [c for c in (ctx_a + ctx_b) if _condition_signature(c) in ctx_diff_sigs]
    evidence_conditions = diff_conds + ctx_diff
    unsupported_conditions = [
        condition for condition in evidence_conditions
        if not _condition_has_source_support(condition)
    ]
    if unsupported_conditions:
        provenance["condition_ids"] = list(dict.fromkeys(
            provenance["condition_ids"]
            + [str(condition.get("cond_id")) for condition in unsupported_conditions if condition.get("cond_id")]
        ))
        return ConflictResult(
            disagreement_type="ABSTAIN",
            differentiating_conditions=evidence_conditions,
            differentiating_factors=sorted({
                _canonical_factor(condition.get("factor_id") or condition.get("attribute"))
                for condition in unsupported_conditions
            } - {""}),
            explanation="Cannot verify the source support for one or more conditions that distinguish these recommendations.",
            abstain_reason="condition_source_support_unverified",
            **provenance,
        )
    ctx_factor_names = {
        _canonical_factor(c.get("factor_id") or c.get("attribute"))
        for c in (ctx_diff or (ctx_a + ctx_b))
        if c.get("factor_id") or c.get("attribute")
    }

    cert_a = (ev_a or {}).get("certainty", "Ungraded")
    cert_b = (ev_b or {}).get("certainty", "Ungraded")
    grade_a = _evidence_grade(cert_a)
    grade_b = _evidence_grade(cert_b)
    graded_cert_diff = bool(grade_a is not None and grade_b is not None and grade_a != grade_b)
    ctx_a_factors = {_canonical_factor(c.get("factor_id") or c.get("attribute")) for c in ctx_a}
    ctx_b_factors = {_canonical_factor(c.get("factor_id") or c.get("attribute")) for c in ctx_b}
    shared_ctx_factors = ctx_a_factors & ctx_b_factors

    different_context = (
        guid_a.get("jurisdiction") != guid_b.get("jurisdiction")
        or guid_a.get("care_setting") != guid_b.get("care_setting")
    )
    shared_numeric_target_diff = any(
        _canonical_factor(c.get("factor_id") or c.get("attribute")) in shared_ctx_factors
        and c.get("operator") in (">=", "<=", ">", "<", "between")
        for c in ctx_diff
    )
    has_shared_numeric_conflict = shared_numeric_target_diff or any(
        c1.get("operator") in (">", ">=", "<", "<=", "between")
        and c2.get("operator") in (">", ">=", "<", "<=", "between")
        and _canonical_factor(c1.get("factor_id") or c1.get("attribute"))
        == _canonical_factor(c2.get("factor_id") or c2.get("attribute"))
        and _condition_signature(c1) != _condition_signature(c2)
        for c1 in elig_a
        for c2 in elig_b
    )
    sl_a = str(rec_a.get("strength_level") or "unknown").lower()
    sl_b = str(rec_b.get("strength_level") or "unknown").lower()
    strength_level_diff = bool(sl_a != "unknown" and sl_b != "unknown" and sl_a != sl_b)
    same_polarity = (rec_a.get("direction") == "against") == (rec_b.get("direction") == "against")

    if (graded_cert_diff or shared_numeric_target_diff) and not diff_conds:
        all_e_conds = diff_conds + ctx_diff
        all_e_factors = sorted(set(diff_factors) | ctx_factor_names)
        return ConflictResult(
            disagreement_type="Evidence difference",
            differentiating_conditions=all_e_conds or (ctx_a + ctx_b),
            differentiating_factors=all_e_factors,
            explanation=f"Guidelines rely on different evidence certainty/benefit-risk judgments ({cert_a} vs {cert_b}).",
            **provenance,
        )

    if different_context and same_polarity and not has_shared_numeric_conflict and (not diff_conds or bool(ctx_diff)):
        return ConflictResult(
            disagreement_type="Context difference",
            differentiating_conditions=ctx_diff or (ctx_a + ctx_b) or diff_conds,
            differentiating_factors=sorted(ctx_factor_names | set(diff_factors)),
            explanation=f"Recommendations reflect different care settings or jurisdictions ({guid_a.get('jurisdiction')} vs {guid_b.get('jurisdiction')}).",
            **provenance,
        )

    if not diff_conds and not ctx_diff and not _opposing_directions(rec_a, rec_b):
        if ev_a and ev_b and strength_level_diff and rec_a.get("direction") == rec_b.get("direction"):
            return ConflictResult(
                disagreement_type="Evidence difference",
                explanation=f"Guidelines use different recommendation strengths ({sl_a} vs {sl_b}).",
                **provenance,
            )
        return ConflictResult(
            disagreement_type="No conflict",
            explanation="The recommendations have matching direction and applicability conditions.",
            **provenance,
        )

    if diff_conds:
        overlap = _eligibility_overlap(elig_a, elig_b)
        if _opposing_directions(rec_a, rec_b) and overlap is True:
            return ConflictResult(
                disagreement_type="Genuine disagreement",
                differentiating_conditions=diff_conds,
                differentiating_factors=diff_factors,
                explanation="Opposing recommendations can both apply to at least one patient profile; preserve uncertainty.",
                **provenance,
            )
        if _opposing_directions(rec_a, rec_b) and overlap is None:
            return ConflictResult(
                disagreement_type="ABSTAIN",
                differentiating_conditions=diff_conds,
                differentiating_factors=diff_factors,
                explanation="Could not determine whether the opposing eligibility rules overlap within the supported evaluation bounds.",
                abstain_reason="eligibility_overlap_unbounded",
                **provenance,
            )
        return ConflictResult(
            disagreement_type="Applicability difference",
            differentiating_conditions=diff_conds,
            differentiating_factors=diff_factors,
            explanation=f"Recommendations differ on applicability conditions involving: {', '.join(diff_factors)}.",
            **provenance,
        )

    if ev_a and ev_b and strength_level_diff and rec_a.get("direction") == rec_b.get("direction"):
        return ConflictResult(
            disagreement_type="Evidence difference",
            differentiating_conditions=ctx_a + ctx_b,
            differentiating_factors=sorted(ctx_factor_names),
            explanation=f"Guidelines rely on different recommendation strengths ({sl_a} vs {sl_b}).",
            **provenance,
        )

    if ctx_diff and different_context:
        return ConflictResult(
            disagreement_type="Context difference",
            differentiating_conditions=ctx_diff,
            differentiating_factors=sorted(ctx_factor_names),
            explanation=f"Recommendations reflect different clinical/care contexts ({guid_a.get('jurisdiction')} vs {guid_b.get('jurisdiction')}).",
            **provenance,
        )

    if not _opposing_directions(rec_a, rec_b):
        return ConflictResult(
            disagreement_type="No conflict",
            differentiating_conditions=ctx_diff,
            differentiating_factors=sorted(ctx_factor_names),
            explanation="The recommendations do not have opposing directions.",
            **provenance,
        )

    return ConflictResult(
        disagreement_type="Genuine disagreement",
        differentiating_conditions=ctx_a + ctx_b,
        differentiating_factors=sorted(ctx_factor_names),
        explanation="Recommendations disagree under comparable applicability conditions; preserve uncertainty.",
        **provenance,
    )
