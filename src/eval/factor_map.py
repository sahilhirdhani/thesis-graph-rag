"""
factor_map.py — evaluation glue between benchmark_48.json and src/kg/variables.py.

The benchmark labels its missing information with composite names
("frailty_or_metabolic_instability", "dialysis_or_transplant_status", ...).
The knowledge graph uses one-concept variables. This file maps each benchmark
label onto the variables that satisfy it, so that the variables the pipeline
decides to ask about can be scored against `missing_factors`.

It is used ONLY for evaluation: nothing in src/kg or src/engine may import it,
so the pipeline is never tuned to the benchmark's label names.

Location: <project>/src/eval/factor_map.py
Check:    python src/eval/factor_map.py      (verifies coverage against data/benchmark_48.json)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src" / "kg"))
from variables import VARIABLES, derive, normalize  # noqa: E402

BENCHMARK = ROOT / "data" / "benchmark_48.json"

# A benchmark factor counts as "identified" if the pipeline asks about ANY of its variables.
FACTOR_TO_VARIABLES: dict[str, set[str]] = {
    "5_year_KFRE":                                     {"kfre_5yr"},
    "HbA1c":                                           {"hba1c"},
    "age":                                             {"age", "age_group"},
    "age_group_adult_vs_child":                        {"age_group", "age"},
    "age_or_diuretic_use":                             {"age", "on_diuretic", "hypovolemia_risk"},
    "albuminuria_or_hf_indication":                    {"uACR", "uacr_a_category", "heart_failure"},
    "already_on_sglt2i":                               {"on_sglt2i", "starting_sglt2i"},
    "already_on_sglt2i_vs_naive":                      {"on_sglt2i", "starting_sglt2i"},
    "care_setting_jurisdiction":                       {"jurisdiction", "care_setting"},
    "concurrent_rasi_initiation_or_hypovolemia_risk":  {"starting_rasi", "hypovolemia_risk", "on_diuretic"},
    "current_glucose_meds":                            {"on_insulin", "on_sulfonylurea", "on_meglitinide",
                                                        "on_metformin", "on_glp1ra"},
    "currently_on_sglt2i_or_unsuitable":               {"on_sglt2i", "sglt2i_unsuitable"},
    "cvd_or_diabetes":                                 {"ischemic_cvd", "diabetes_type", "has_diabetes", "cv_risk_10yr"},
    "diabetes_status":                                 {"diabetes_type", "has_diabetes"},
    "diabetes_type":                                   {"diabetes_type", "has_diabetes"},
    "dialysis_or_transplant_status":                   {"dialysis", "kidney_transplant"},
    "dipstick_type":                                   {"dipstick_type"},
    "dual_antiplatelet_or_bleeding_risk":              {"on_multiple_antiplatelets", "bleeding_risk_high"},
    "eGFR":                                            {"eGFR", "ckd_g_category"},
    "fasting_or_ketogenic_diet":                       {"intermittent_fasting", "ketogenic_diet"},
    "frailty_or_fall_risk":                            {"frailty", "fall_risk"},
    "frailty_or_metabolic_instability":                {"frailty", "metabolically_unstable"},
    "glycemic_or_cv_goal":                             {"treatment_goal"},
    "guideline_version_or_organization":               {"guideline_version", "guideline", "jurisdiction"},
    "guideline_version_preference":                    {"guideline_version"},
    "heart_failure_or_t2d_comorbidity":                {"heart_failure", "diabetes_type"},
    "hypertension_status":                             {"hypertension"},
    "jurisdiction_or_care_setting":                    {"jurisdiction", "care_setting"},
    "modifiable_hyperkalemia_causes":                  {"hyperkalemia_reversible_cause", "on_nsaid"},
    "muscle_mass_extremes_or_dosing_decision":         {"muscle_mass_extreme", "gfr_decision_critical"},
    "persistent_albuminuria_above_300":                {"albuminuria_persistent", "uACR"},
    "pregnancy_status":                                {"pregnant", "planning_pregnancy"},
    "primary_vs_secondary_prevention":                 {"ischemic_cvd"},
    "rapid_progression_or_aki_history":                {"egfr_rapid_decline", "aki_history"},
    "reliable_contraception":                          {"reliable_contraception"},
    "serum_potassium":                                 {"serum_potassium"},
    "uACR":                                            {"uACR", "uacr_a_category"},
    "uACR_trend":                                      {"uacr_increasing"},
    "volume_depletion_signs":                          {"volume_depletion"},
    # benchmark2_48.json (written for v2; mapping fixed when the cases were written, before any v2 run)
    "serum_calcium_or_pth":                            set(),   # no calcium/PTH variable in the graph
    "iron_status":                                     {"iron_deficiency", "serum_ferritin"},
    "esa_phase":                                       {"on_esa"},
    "prognosis_or_expected_benefit":                   {"limited_life_expectancy"},
    "vitamin_d_deficiency":                            {"vitamin_d_deficiency"},
    "recent_hemodynamic_therapy_start":                {"starting_rasi", "starting_sglt2i"},
    "contrast_route":                                  {"contrast_procedure"},
    "dka_risk":                                        {"dka_risk"},
    "recurrent_genital_infections":                    {"genital_infection"},
    "nephrotoxic_or_narrow_window_drug":               {"on_lithium_or_cni", "on_nsaid"},
    "frailty_or_weight_loss":                          {"frailty"},
    "uric_acid_level_or_precipitant":                  {"symptomatic_hyperuricemia", "gout"},
    "hyperkalaemia_history":                           {"hyperkalemia_uncontrolled", "serum_potassium"},
    "proteinuria":                                     {"uACR", "uacr_a_category"},
    "transplant_candidacy":                            {"kidney_transplant"},
}

# benchmark `patient_known` key -> function(value) -> {variable: canonical value}
# Used to test the fact extractor: what it pulls from the query should match these.
# Keys mapped to {} carry no variable on purpose (see notes).
PATIENT_KNOWN_TO_FACTS = {
    "active_foot_ulcer":         lambda v: {"active_foot_disease": bool(v)},
    "age_group":                 lambda v: {"age_group": v},
    "childbearing_potential":    lambda v: {"childbearing_potential": bool(v)},
    "ckd":                       lambda v: {},      # every case is CKD; not a decision variable
    "ckd_stage":                 lambda v: {"ckd_g_category": v},
    "creatinine_rise_pct":       lambda v: {"creatinine_rise_pct": float(v)},
    "cvd":                       lambda v: {},      # "CVD" is broader than established ischaemic CVD (CONF_22 asks exactly that)
    "diabetes":                  lambda v: {"has_diabetes": bool(v)},
    "diabetes_type":             lambda v: {"diabetes_type": {"T2D": "T2", "T1D": "T1"}.get(v, v)},
    "eGFR":                      lambda v: {"eGFR": float(v)},
    "eGFR_cr":                   lambda v: {"eGFR": float(v), "egfr_method": "creatinine"},
    "hypertension":              lambda v: {"hypertension": bool(v)},
    "on_acei":                   lambda v: {"on_rasi": bool(v)},
    "on_max_acei":               lambda v: {"on_rasi": bool(v), "rasi_max_tolerated": bool(v)},
    "on_max_rasi":               lambda v: {"on_rasi": bool(v), "rasi_max_tolerated": bool(v)},
    "on_sglt2i":                 lambda v: {"on_sglt2i": bool(v)},
    "primary_diagnosis":         lambda v: {"primary_kidney_disease": v},
    "screening_for_proteinuria": lambda v: {},      # describes the question, not the patient
    "serum_potassium":           lambda v: {"serum_potassium": float(v)},
    "sex":                       lambda v: {"sex": v},
    "starting_rasi":             lambda v: {"starting_rasi": bool(v)},
    "starting_sglt2i":           lambda v: {"starting_sglt2i": bool(v)},
    "uACR_mg_g":                 lambda v: {"uACR": normalize("uACR", v, "mg/g")},
    "uACR_mg_mmol":              lambda v: {"uACR": float(v)},
    # used by the dev cases (data/dev/dev_cases.json)
    "on_insulin":                lambda v: {"on_insulin": bool(v)},
    "acute_illness":             lambda v: {"acute_illness": bool(v)},
    "serum_bicarbonate":         lambda v: {"serum_bicarbonate": float(v)},
    "hba1c_mmol_mol":            lambda v: {"hba1c": float(v)},
    "age":                       lambda v: {"age": float(v)},
    # benchmark2_48.json
    "anaemia":                   lambda v: {"anaemia": bool(v)},
    "on_esa":                    lambda v: {"on_esa": bool(v)},
    "atrial_fibrillation":       lambda v: {"atrial_fibrillation": bool(v)},
    "egfr_drop_pct":             lambda v: {"egfr_drop_pct": float(v)},
    "haematuria":                lambda v: {"haematuria": bool(v)},
}


def gold_facts(case: dict) -> dict:
    """Canonical facts for a case's `patient_known`, with derived variables filled."""
    facts = {}
    for k, v in (case.get("patient_known") or {}).items():
        facts.update(PATIENT_KNOWN_TO_FACTS[k](v))
    return derive(facts)[0]


def score_factors(case: dict, asked: set[str]) -> dict:
    """Compare the variables the pipeline asked about with the case's missing_factors.
    recall    = share of benchmark factors covered by at least one asked variable
    precision = share of asked variables that belong to some benchmark factor
    For cases with requires_clarification=false, success means asking nothing."""
    factors = case.get("missing_factors") or []
    if not case.get("requires_clarification"):
        return {"recall": None, "precision": None, "correct_no_ask": not asked}
    hit = [f for f in factors if FACTOR_TO_VARIABLES[f] & asked]
    relevant = set().union(*(FACTOR_TO_VARIABLES[f] for f in factors)) if factors else set()
    return {
        "recall": len(hit) / len(factors) if factors else 1.0,
        "precision": len(asked & relevant) / len(asked) if asked else 0.0,
        "missed": [f for f in factors if f not in hit],
        "extra": sorted(asked - relevant),
    }


def check_coverage() -> None:
    cases = json.loads(BENCHMARK.read_text(encoding="utf-8"))["cases"]
    problems = []
    for f, vs in FACTOR_TO_VARIABLES.items():
        problems += [f"{f} -> unknown variable {v}" for v in vs if v not in VARIABLES]
    for c in cases:
        for f in c.get("missing_factors") or []:
            if f not in FACTOR_TO_VARIABLES:
                problems.append(f"{c['case_id']}: unmapped factor {f}")
        for k in (c.get("patient_known") or {}):
            if k not in PATIENT_KNOWN_TO_FACTS:
                problems.append(f"{c['case_id']}: unmapped patient_known key {k}")
        try:
            gold_facts(c)
        except ValueError as e:
            problems.append(f"{c['case_id']}: {e}")
        # a factor the benchmark says is missing must not already be known from the query
        known = set(gold_facts(c))
        for f in c.get("missing_factors") or []:
            if FACTOR_TO_VARIABLES.get(f, set()) <= known:
                problems.append(f"{c['case_id']}: factor {f} is already known from patient_known")

    used = set().union(*FACTOR_TO_VARIABLES.values())
    n_factors = sum(len(c.get("missing_factors") or []) for c in cases)
    print(f"{len(cases)} cases, {n_factors} factor slots, {len(FACTOR_TO_VARIABLES)} distinct labels "
          f"-> {len(used)} of {len(VARIABLES)} variables")
    print("problems:" if problems else "coverage OK: every factor and patient_known key maps to real variables")
    for p in problems:
        print("  ", p)

    # sanity check of the scorer on one case
    case = next(c for c in cases if c["case_id"] == "CONF_03")
    print("\nCONF_03 example:", case["missing_factors"])
    print("  asks {on_sglt2i, dialysis}:", score_factors(case, {"on_sglt2i", "dialysis"}))
    print("  asks {diabetes_type}:      ", score_factors(case, {"diabetes_type"}))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    check_coverage()
