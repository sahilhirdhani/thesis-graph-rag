from __future__ import annotations

import re
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field

from src.kg.schema import PatientStateValue


class PatientProfile(BaseModel):
    """Three-valued patient state: known, unknown, or conflicting."""

    known: dict[str, Any] = Field(default_factory=dict)
    unknown: set[str] = Field(default_factory=set)
    conflicting: dict[str, list[Any]] = Field(default_factory=dict)

    def state_of(self, factor_key: str) -> PatientStateValue:
        k = factor_key.lower().replace("factor_", "")
        if k in self.conflicting:
            return PatientStateValue.CONFLICTING
        if k in self.known:
            return PatientStateValue.KNOWN
        return PatientStateValue.UNKNOWN

    def get_value(self, factor_key: str) -> Any:
        k = factor_key.lower().replace("factor_", "")
        return self.known.get(k)

    def with_update(self, factor_key: str, value: Any) -> "PatientProfile":
        k = factor_key.lower().replace("factor_", "")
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


def evaluate_condition(
    cond: dict[str, Any],
    profile: PatientProfile,
) -> Literal["SATISFIED", "VIOLATED", "UNKNOWN"]:
    """Evaluate a single Condition dict under 3-valued patient logic."""
    fkey = (cond.get("factor_id") or cond.get("attribute") or "").lower().replace("factor_", "")
    if not fkey or profile.state_of(fkey) != PatientStateValue.KNOWN:
        return "UNKNOWN"

    pval = profile.get_value(fkey)
    op = cond.get("operator", "==")
    target_raw = cond.get("normalized_value") or cond.get("value") or ""

    if op == "between":
        parts = [float(x) for x in re.split(r"[-–]", str(target_raw)) if x.strip()]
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
    p_str = str(pval).strip().lower()
    t_str = str(target_raw).strip().lower()
    if op == "==":
        return "SATISFIED" if p_str == t_str else "VIOLATED"
    if op == "!=":
        return "SATISFIED" if p_str != t_str else "VIOLATED"
    return "UNKNOWN"


def evaluate_recommendation(
    conditions: list[dict[str, Any]],
    profile: PatientProfile,
) -> Literal["APPLICABLE", "NOT_APPLICABLE", "INDETERMINATE"]:
    """Evaluate recommendation applicability from its inclusion and exclusion conditions."""
    if not conditions:
        return "APPLICABLE"

    has_unknown = False
    for cond in conditions:
        res = evaluate_condition(cond, profile)
        role = cond.get("role", "inclusion")
        if role == "exclusion":
            if res == "SATISFIED":
                return "NOT_APPLICABLE"
            if res == "UNKNOWN":
                has_unknown = True
        else:
            if res == "VIOLATED":
                return "NOT_APPLICABLE"
            if res == "UNKNOWN":
                has_unknown = True

    return "INDETERMINATE" if has_unknown else "APPLICABLE"


class ConflictResult(BaseModel):
    disagreement_type: Literal[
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
    """Algorithm 3: 5-way condition-aware disagreement classifier with ABSTAIN guard."""
    if not rec_a.get("passage_id") or not rec_b.get("passage_id"):
        return ConflictResult(
            disagreement_type="ABSTAIN",
            explanation="Insufficient source passage grounding for one or both recommendations.",
        )

    # 1. Temporal difference
    if supersedes_edge or (
        guid_a.get("organization") == guid_b.get("organization")
        and guid_a.get("version") != guid_b.get("version")
    ):
        return ConflictResult(
            disagreement_type="Temporal difference",
            explanation=f"{guid_a.get('guideline_id')} and {guid_b.get('guideline_id')} represent different versions from {guid_a.get('organization')}.",
        )

    # 2. Applicability difference (symmetric difference on normalized conditions)
    def _sig(c: dict[str, Any]) -> tuple:
        return (
            (c.get("factor_id") or c.get("attribute") or "").lower(),
            c.get("operator"),
            str(c.get("normalized_value") or c.get("value") or "").lower(),
            c.get("role", "inclusion"),
        )

    sig_a = {_sig(c) for c in conds_a}
    sig_b = {_sig(c) for c in conds_b}
    diff_sigs = sig_a ^ sig_b
    diff_conds = [c for c in (conds_a + conds_b) if _sig(c) in diff_sigs]
    diff_factors = sorted(
        {
            (c.get("factor_id") or c.get("attribute") or "").lower().replace("factor_", "")
            for c in diff_conds
            if c.get("factor_id") or c.get("attribute")
        }
    )

    if diff_conds:
        return ConflictResult(
            disagreement_type="Applicability difference",
            differentiating_conditions=diff_conds,
            differentiating_factors=diff_factors,
            explanation=f"Recommendations differ on applicability conditions involving: {', '.join(diff_factors)}.",
        )

    # 3. Context difference
    if (
        guid_a.get("jurisdiction") != guid_b.get("jurisdiction")
        or guid_a.get("care_setting") != guid_b.get("care_setting")
    ) and rec_a.get("direction") == rec_b.get("direction"):
        return ConflictResult(
            disagreement_type="Context difference",
            explanation=f"Recommendations reflect different jurisdictions/settings ({guid_a.get('jurisdiction')} vs {guid_b.get('jurisdiction')}).",
        )

    # 4. Evidence difference
    if ev_a and ev_b and (
        ev_a.get("certainty") != ev_b.get("certainty")
        or rec_a.get("strength") != rec_b.get("strength")
    ):
        return ConflictResult(
            disagreement_type="Evidence difference",
            explanation=f"Guidelines rely on different evidence certainty/strength ({ev_a.get('certainty')} vs {ev_b.get('certainty')}).",
        )

    # 5. Genuine disagreement
    return ConflictResult(
        disagreement_type="Genuine disagreement",
        explanation="Recommendations disagree under comparable applicability conditions; preserve uncertainty.",
    )
