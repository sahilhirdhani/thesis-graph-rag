from __future__ import annotations

import math
import re
from typing import Any, Mapping, Optional

_FACTOR_SOURCE_ALIASES: dict[str, tuple[str, ...]] = {
    "egfr": ("eGFR", "GFR", "glomerular filtration rate"),
    "uacr": (
        "uACR",
        "ACR",
        "urine ACR",
        "urinary albumin",
        "albuminuria",
        "albumin to creatinine ratio",
        "albumin-to-creatinine ratio",
    ),
    "sbp": ("SBP", "systolic blood pressure"),
    "serum_potassium": ("potassium", "serum potassium", "K+"),
    "hba1c": ("HbA1c", "A1C", "glycated hemoglobin"),
    "hemoglobin": ("hemoglobin", "haemoglobin", "hemoglobin concentration"),
    "serum_ferritin": ("ferritin", "serum ferritin"),
    "serum_bicarbonate": ("bicarbonate", "serum bicarbonate"),
    "age": ("age", "years old"),
    "ckd": ("CKD", "chronic kidney disease"),
    "diabetes_type": ("diabetes", "type 2 diabetes", "T2D", "T2DM", "DM"),
    "heart_failure": ("heart failure", "HF"),
    "hypertension": ("hypertension", "high blood pressure"),
    "kidney_transplant": ("kidney transplant", "transplant recipient"),
    "dialysis": ("dialysis", "kidney replacement therapy", "KRT"),
    "pregnancy": ("pregnancy", "pregnant"),
    "reliable_contraception": ("reliable contraception", "contraception"),
    "adpkd": ("ADPKD", "autosomal dominant polycystic kidney disease", "polycystic kidney disease"),
    "active_foot_disease": ("active foot disease", "foot complication"),
    "frailty": ("frailty", "frail", "history of falls", "recurrent falls", "sarcopenia"),
    "currently_on_sglt2i": (
        "SGLT2 inhibitor",
        "SGLT2i",
        "sodium-glucose cotransporter 2 inhibitor",
    ),
    "volume_depletion": ("volume depletion", "dehydration"),
    "fasting_or_ketogenic_diet": ("fasting", "ketogenic diet", "Ramadan"),
    "5_year_kfre": ("5-year kidney failure risk", "kidney failure risk equation", "KFRE"),
    "dipstick_type": ("dipstick", "reagent strip", "ACR-specific"),
    "established_cvd": ("established CVD", "cardiovascular disease"),
    "muscle_mass_extremes": ("extremes of muscle mass", "low muscle mass", "high muscle mass"),
    "current_glucose_meds": ("glucose-lowering medication", "diabetes medication"),
    "concurrent_rasi": ("RAS inhibitor", "ACE inhibitor", "ARB", "renin-angiotensin"),
    "modifiable_hyperkalemia": ("hyperkalemia", "hyperkalaemia", "modifiable risk factor"),
    "rapid_progression": ("rapid progression", "rapidly progressive"),
}
_VALUE_SOURCE_ALIASES = {
    "t2d": ("T2D", "T2DM", "type 2 diabetes"),
    "t2dm": ("T2DM", "T2D", "type 2 diabetes"),
    "none": ("none", "without", "no history of"),
    "acr_specific": ("ACR-specific", "albumin-to-creatinine ratio"),
}
_BOOLEAN_TRUE = {"yes", "y", "true", "present", "positive", "active", "1"}
_BOOLEAN_FALSE = {"no", "n", "false", "absent", "negative", "inactive", "0", "none"}
_FACTOR_STOP_WORDS = {"current", "patient", "status", "serum", "urine", "the", "of", "on"}


def _phrase_pattern(phrase: str) -> Optional[str]:
    terms = [
        term for term in re.findall(r"[a-z0-9+]+", phrase.lower())
        if term not in _FACTOR_STOP_WORDS
    ]
    if not terms:
        return None
    return r"(?<!\w)" + r"[\s\-–]+".join(re.escape(term) for term in terms) + r"(?!\w)"


def _check_boolean_polarity(
    raw_value: str,
    text: str,
    matched_factor_patterns: list[str],
) -> Optional[str]:
    negative = False
    for pattern in matched_factor_patterns:
        prefix_re = rf"\b(?:without|no(?:\s+history\s+of)?|absent|negative\s+for|inactive|denies|does\s+not\s+have|not)\s+(?:the\s+)?{pattern}"
        for match in re.finditer(prefix_re, text):
            if not re.search(r"\bwith\s+(?:or|and)\s+$", text[: match.start()]):
                negative = True
                break
        if negative:
            break
        suffix_re = rf"{pattern}(?:[\s,():-]+\w+){{0,4}}[\s,():-]+\b(?:absent|negative|inactive|no)\b"
        if re.search(suffix_re, text):
            negative = True
            break

    if raw_value in _BOOLEAN_TRUE:
        return "boolean_polarity_not_supported" if negative else None
    return None if negative else "boolean_polarity_not_supported"


def condition_source_support_failure(
    condition: Mapping[str, Any],
    source_text: Optional[str] = None,
    require_source_link: bool = True,
) -> Optional[str]:
    """Return a stable failure reason when a condition is not supported by its source passage."""
    if require_source_link and (not condition.get("passage_id") or not condition.get("source_ref")):
        return "source_link_missing"

    text = str(source_text or condition.get("condition_source_text") or "").lower()
    if not text:
        return "source_text_missing"

    factor_id = re.sub(r"^factor_", "", str(condition.get("factor_id") or ""), flags=re.IGNORECASE).lower()
    factor_key = {
        "acr": "uacr",
        "egfr_cr": "egfr",
    }.get(factor_id, factor_id)
    factor_candidates = [
        str(value)
        for value in (
            condition.get("factor_name"),
            condition.get("attribute"),
            condition.get("factor_id"),
            *_FACTOR_SOURCE_ALIASES.get(factor_key, ()),
        )
        if value
    ]
    raw_patterns = [
        _phrase_pattern(re.sub(r"\s*\([^)]*\)", "", re.sub(r"^factor_", "", value, flags=re.IGNORECASE)))
        for value in factor_candidates
    ]
    factor_patterns = list(dict.fromkeys(p for p in raw_patterns if p is not None))
    matched_factor_patterns = [pattern for pattern in factor_patterns if re.search(pattern, text)]
    if factor_patterns and not matched_factor_patterns:
        return "factor_not_found_in_source"

    raw_value = str(condition.get("value") or condition.get("normalized_value") or "").strip().lower()
    if raw_value in _BOOLEAN_TRUE | _BOOLEAN_FALSE and condition.get("value_type") == "boolean":
        return _check_boolean_polarity(raw_value, text, matched_factor_patterns)

    num_regex = r"\d+(?:\.\d+)?" if condition.get("operator") == "between" else r"(?<!\d)-?\d+(?:\.\d+)?"
    clean_raw_value = raw_value.replace(",", "")
    numeric_values = re.findall(num_regex, clean_raw_value)
    if numeric_values:
        clean_text = text.replace(",", "")
        source_nums = [float(v) for v in re.findall(num_regex, clean_text)]
        target_nums = [float(v) for v in numeric_values]
        if any(not any(math.isclose(target, src, rel_tol=1e-3) for src in source_nums) for target in target_nums):
            return "numeric_value_not_found_in_source"
        return None

    if raw_value in _BOOLEAN_TRUE | _BOOLEAN_FALSE:
        return _check_boolean_polarity(raw_value, text, matched_factor_patterns)

    if raw_value:
        value_candidates = _VALUE_SOURCE_ALIASES.get(raw_value, (raw_value,))
        value_patterns = [p for value in value_candidates if (p := _phrase_pattern(value)) is not None]
        if value_patterns and not any(re.search(pattern, text) for pattern in value_patterns):
            return "categorical_value_not_found_in_source"
    return None
