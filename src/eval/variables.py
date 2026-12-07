"""
variables.py — File 3 of the CKD GraphRAG pipeline.

The controlled vocabulary of facts the pipeline can know about a case. Every
rule condition in the knowledge graph refers to one of these variables, the fact
extractor maps the user's query onto them, and the question planner asks about
them. Nothing outside this list can be a condition or a question.

Design rules
  * One concept per variable (no "X_or_Y" variables). Composite benchmark labels
    are mapped onto these in src/eval/factor_map.py, never here.
  * One canonical unit per numeric variable; `normalize()` converts other units
    (e.g. ACR mg/g -> mg/mmol, HbA1c % -> mmol/mol).
  * Derived variables (CKD G/A category, age group, has_diabetes) are computed
    from their inputs by `derive()`, so a rule can use either form.
  * Three groups: patient (clinical facts), medication (current/starting drugs),
    context (which guideline, jurisdiction or goal applies). Context variables
    resolve disagreements *between guidelines*; they are not patient facts.

Location: <project>/src/kg/variables.py      (no third-party dependencies)
Self-test: python src/kg/variables.py
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Variable:
    name: str
    type: str                                   # bool | number | category
    group: str                                  # patient | medication | context
    question: str                               # how to ask for it (planner merges several)
    unit: str | None = None                     # canonical unit for numbers
    values: tuple[str, ...] = ()                # allowed values for categories
    range: tuple[float, float] | None = None    # plausible range for numbers (input validation)
    synonyms: tuple[str, ...] = ()              # wording the fact extractor should map here
    derived_from: tuple[str, ...] = ()          # set by derive(), not asked directly
    safety: bool = False                        # an unknown value could make an answer unsafe
    default: Any = None                         # assumed when unknown, unless a relevant rule depends on it
    note: str = ""


def _v(*args, **kw) -> Variable:
    return Variable(*args, **kw)


VARIABLES: dict[str, Variable] = {v.name: v for v in [
    # ------------------------------------------------------------------ context
    _v("guideline", "category", "context",
       "Which guideline should the answer follow?",
       values=("KDIGO_2024", "NICE_NG203", "ADA_2025", "ADA_2024", "ADA", "UKKA_2023", "any"),
       synonyms=("according to KDIGO", "per NICE", "ADA Standards of Care", "UKKA"),
       note="Usually set from the query text; 'ADA' = ADA named without a year (edition unspecified)."),
    _v("guideline_version", "category", "context",
       "Which edition of the guideline do you mean — the current one or an earlier edition?",
       values=("latest", "ADA_2024", "ADA_2025"),
       note="Asked when a source is named without a year and its editions differ."),
    _v("jurisdiction", "category", "context",
       "Is the patient managed under UK (NICE/UKKA), US (ADA) or international (KDIGO) practice?",
       values=("UK", "US", "international"),
       synonyms=("NHS", "United Kingdom", "United States", "US practice")),
    _v("care_setting", "category", "context",
       "Is the patient being managed in primary care or by a kidney specialist?",
       values=("primary_care", "specialist"),
       synonyms=("GP", "general practice", "nephrology clinic")),
    _v("treatment_goal", "category", "context",
       "Is the treatment mainly for blood glucose control or for cardiovascular and kidney protection?",
       values=("glycemic", "cardio_renal_protection")),

    # ---------------------------------------------------------- demographics
    _v("age", "number", "patient", "How old is the patient?", unit="years", range=(0, 120)),
    _v("age_group", "category", "patient", "Is the patient an adult or a child?",
       values=("adult", "child"), derived_from=("age",), default="adult",
       synonyms=("paediatric", "young person", "adolescent")),
    _v("sex", "category", "patient", "What is the patient's sex?", values=("female", "male"),
       synonyms=("woman", "man")),
    _v("childbearing_potential", "bool", "patient", "Is the patient of childbearing potential?",
       synonyms=("woman of childbearing age",)),
    _v("pregnant", "bool", "patient", "Is the patient pregnant?", safety=True),
    _v("planning_pregnancy", "bool", "patient", "Is the patient planning a pregnancy?", safety=True),
    _v("reliable_contraception", "bool", "patient", "Is the patient using reliable contraception?",
       safety=True),
    _v("breastfeeding", "bool", "patient", "Is the patient breastfeeding?", safety=True),

    # ---------------------------------------------------- kidney function
    _v("eGFR", "number", "patient", "What is the patient's current eGFR?",
       unit="mL/min/1.73m²", range=(1, 200), synonyms=("GFR", "estimated GFR", "kidney function")),
    _v("ckd_g_category", "category", "patient", "What is the patient's CKD GFR category (G1–G5)?",
       values=("G1", "G2", "G3a", "G3b", "G4", "G5"), derived_from=("eGFR",),
       synonyms=("CKD stage", "stage 3", "G3b")),
    _v("uACR", "number", "patient", "What is the patient's urine albumin-to-creatinine ratio (ACR)?",
       unit="mg/mmol", range=(0, 2000), synonyms=("UACR", "ACR", "albuminuria", "urine albumin"),
       note="Canonical mg/mmol; 1 mg/mmol = 8.84 mg/g."),
    _v("uacr_a_category", "category", "patient", "What is the patient's albuminuria category (A1–A3)?",
       values=("A1", "A2", "A3"), derived_from=("uACR",)),
    _v("uacr_increasing", "bool", "patient", "Has the patient's ACR been rising over time?",
       synonyms=("continuously increasing albuminuria",)),
    _v("albuminuria_persistent", "bool", "patient",
       "Is the albuminuria persistent despite current treatment?"),
    _v("egfr_rapid_decline", "bool", "patient",
       "Has the patient had a rapid or sustained decline in eGFR?",
       synonyms=("accelerated progression", "rapidly progressing", "continuously decreasing eGFR")),
    _v("aki_history", "bool", "patient", "Has the patient had an episode of acute kidney injury?",
       synonyms=("AKI",)),
    _v("kfre_5yr", "number", "patient", "What is the patient's 5-year kidney failure risk (KFRE)?",
       unit="%", range=(0, 100), synonyms=("kidney failure risk equation", "KFRE")),
    _v("kfre_2yr", "number", "patient", "What is the patient's 2-year kidney failure risk (KFRE)?",
       unit="%", range=(0, 100)),
    _v("egfr_method", "category", "patient", "Was the eGFR estimated from creatinine alone, or with cystatin C?",
       values=("creatinine", "creatinine_cystatin", "measured")),
    _v("muscle_mass_extreme", "bool", "patient",
       "Does the patient have very high or very low muscle mass (e.g. amputation, bodybuilding, wasting)?",
       synonyms=("sarcopenia", "amputation", "bodybuilder", "muscle wasting")),
    _v("gfr_decision_critical", "bool", "context",
       "Would a more accurate GFR change a decision such as drug dosing or referral?"),
    _v("primary_kidney_disease", "category", "patient", "What is the cause of the patient's kidney disease?",
       values=("diabetic", "hypertensive", "glomerular", "ADPKD", "other", "unknown"),
       synonyms=("polycystic kidney disease", "PKD", "glomerulonephritis")),
    _v("dialysis", "bool", "patient", "Is the patient on dialysis?", safety=True,
       synonyms=("haemodialysis", "peritoneal dialysis", "kidney replacement therapy", "KRT")),
    _v("kidney_transplant", "bool", "patient", "Does the patient have a functioning kidney transplant?",
       safety=True, synonyms=("transplant recipient",)),
    _v("haematuria", "bool", "patient", "Does the patient have haematuria?", synonyms=("hematuria", "blood in urine")),

    # -------------------------------------------------------- comorbidities
    _v("diabetes_type", "category", "patient", "Does the patient have diabetes, and if so which type?",
       values=("none", "T1", "T2"), safety=True, synonyms=("T2D", "T2DM", "type 2 diabetes", "T1DM")),
    _v("has_diabetes", "bool", "patient", "Does the patient have diabetes?", derived_from=("diabetes_type",)),
    _v("hypertension", "bool", "patient", "Does the patient have hypertension?",
       synonyms=("high blood pressure", "HTN")),
    _v("heart_failure", "bool", "patient", "Does the patient have symptomatic heart failure?",
       synonyms=("HFrEF", "HFpEF", "HF")),
    _v("acute_decompensated_hf", "bool", "patient", "Is the patient admitted with acute decompensated heart failure?"),
    _v("ischemic_cvd", "bool", "patient",
       "Does the patient have established ischaemic cardiovascular disease (e.g. MI, coronary disease, ischaemic stroke)?",
       synonyms=("coronary disease", "CAD", "myocardial infarction", "prior stroke", "secondary prevention")),
    _v("cv_risk_10yr", "number", "patient", "What is the patient's estimated 10-year cardiovascular risk?",
       unit="%", range=(0, 100), synonyms=("QRISK", "10-year risk")),
    _v("frailty", "bool", "patient", "Is the patient frail?", synonyms=("frail", "sarcopenia", "elderly frail")),
    _v("fall_risk", "bool", "patient", "Is the patient at high risk of falls?"),
    # added after the full extraction: conditions the guidelines use that the first vocabulary lacked
    _v("symptomatic_hypotension", "bool", "patient", "Does the patient have symptomatic (e.g. postural) hypotension?", safety=True),
    _v("hyperkalemia_uncontrolled", "bool", "patient", "Is hyperkalaemia uncontrolled despite medical treatment?", safety=True),
    _v("surgery_planned", "bool", "patient", "Is surgery or an elective procedure planned?"),
    _v("resistant_hypertension", "bool", "patient",
       "Is blood pressure poorly controlled despite several antihypertensives (resistant/refractory hypertension)?"),
    _v("atrial_fibrillation", "bool", "patient", "Does the patient have atrial fibrillation?", synonyms=("AF", "AFib")),
    _v("on_anticoagulant", "bool", "medication", "Is the patient taking an oral anticoagulant (NOAC/DOAC or warfarin)?",
       synonyms=("apixaban", "rivaroxaban", "edoxaban", "dabigatran", "warfarin", "DOAC", "NOAC")),
    _v("symptomatic_hyperuricemia", "bool", "patient", "Does the patient have gout or symptomatic hyperuricaemia?",
       synonyms=("gout",)),
    _v("sodium_wasting_nephropathy", "bool", "patient", "Does the patient have a sodium-wasting nephropathy?"),
    _v("urinary_outflow_obstruction", "bool", "patient", "Is there urinary tract / renal outflow obstruction (or symptoms of it)?"),
    _v("hyperphosphataemia", "bool", "patient", "Does the patient have hyperphosphataemia (raised serum phosphate)?",
       synonyms=("high phosphate",)),
    _v("vitamin_d_deficiency", "bool", "patient", "Does the patient have vitamin D deficiency?"),
    _v("genital_infection", "bool", "patient", "Does the patient have (or have recurrent) mycotic genital infections?",
       synonyms=("thrush", "genital candidiasis")),
    _v("metabolically_unstable", "bool", "patient", "Is the patient metabolically unstable (e.g. acutely unwell, catabolic)?"),
    _v("active_foot_disease", "bool", "patient",
       "Does the patient have active foot disease (ulceration, infection or ischaemia)?", safety=True,
       synonyms=("foot ulcer", "diabetic foot")),
    _v("amputation_risk", "bool", "patient",
       "Is the patient at high risk of amputation (previous amputation, peripheral vascular disease, neuropathy)?",
       synonyms=("PVD", "peripheral vascular disease", "neuropathy")),
    _v("volume_depletion", "bool", "patient", "Does the patient have signs of extracellular fluid volume depletion?",
       safety=True, synonyms=("dehydration", "hypovolaemia", "volume depleted")),
    _v("hypovolemia_risk", "bool", "patient",
       "Is the patient at high risk of hypovolaemia (e.g. on loop diuretics, elderly)?"),
    _v("acute_illness", "bool", "patient", "Is the patient acutely unwell at the moment?", safety=True,
       synonyms=("sick day", "intercurrent illness")),
    _v("dka_risk", "bool", "patient", "Is the patient at increased risk of diabetic ketoacidosis?"),
    _v("dka_episode", "bool", "patient", "Has the patient developed diabetic ketoacidosis?", safety=True,
       synonyms=("DKA", "ketoacidosis")),
    _v("bleeding_risk_high", "bool", "patient", "Is the patient at high risk of bleeding?"),
    _v("iron_deficiency", "bool", "patient", "Does the patient have iron deficiency?"),

    # ----------------------------------------------------------------- labs
    _v("serum_potassium", "number", "patient", "What is the patient's serum potassium?",
       unit="mmol/L", range=(1.5, 9.0), safety=True, synonyms=("K+", "potassium")),
    _v("hyperkalemia_reversible_cause", "bool", "patient",
       "Is there a reversible cause of the high potassium (e.g. NSAIDs, potassium supplements, diet)?"),
    _v("hba1c", "number", "patient", "What is the patient's HbA1c?", unit="mmol/mol", range=(15, 200),
       synonyms=("A1C", "glycated haemoglobin"), note="Canonical mmol/mol; % is converted."),
    _v("creatinine_rise_pct", "number", "patient",
       "By how much has serum creatinine risen from baseline (%)?", unit="%", range=(-100, 500)),
    _v("egfr_drop_pct", "number", "patient", "By how much has eGFR fallen from baseline (%)?",
       unit="%", range=(-100, 100)),
    _v("haemoglobin", "number", "patient", "What is the patient's haemoglobin?", unit="g/L", range=(30, 220),
       synonyms=("Hb", "hemoglobin")),
    _v("serum_bicarbonate", "number", "patient", "What is the patient's serum bicarbonate?",
       unit="mmol/L", range=(5, 45), synonyms=("bicarbonate", "HCO3")),
    _v("serum_ferritin", "number", "patient", "What is the patient's serum ferritin?",
       unit="micrograms/L", range=(0, 5000)),

    # ---------------------------------------------------------- medications
    _v("on_rasi", "bool", "medication", "Is the patient taking an ACE inhibitor or ARB?",
       synonyms=("ACEi", "ARB", "RAS inhibitor", "ramipril", "losartan", "lisinopril")),
    _v("rasi_max_tolerated", "bool", "medication", "Is the ACE inhibitor/ARB at the maximum tolerated dose?"),
    _v("starting_rasi", "bool", "medication",
       "Is an ACE inhibitor/ARB being started or its dose increased now?"),
    _v("on_sglt2i", "bool", "medication", "Is the patient already taking an SGLT2 inhibitor?",
       synonyms=("SGLT2i", "dapagliflozin", "empagliflozin", "canagliflozin", "gliflozin")),
    _v("starting_sglt2i", "bool", "medication", "Is an SGLT2 inhibitor being started now?"),
    _v("sglt2i_unsuitable", "bool", "medication", "Is an SGLT2 inhibitor unsuitable or not tolerated for this patient?"),
    _v("on_ns_mra", "bool", "medication", "Is the patient taking finerenone (a nonsteroidal MRA)?",
       synonyms=("finerenone", "ns-MRA")),
    _v("on_glp1ra", "bool", "medication", "Is the patient taking a GLP-1 receptor agonist?",
       synonyms=("semaglutide", "liraglutide", "dulaglutide", "GLP-1 RA")),
    _v("on_metformin", "bool", "medication", "Is the patient taking metformin?"),
    _v("on_insulin", "bool", "medication", "Is the patient taking insulin?"),
    _v("on_sulfonylurea", "bool", "medication", "Is the patient taking a sulfonylurea?",
       synonyms=("gliclazide", "glimepiride", "SU")),
    _v("on_meglitinide", "bool", "medication", "Is the patient taking a meglitinide?", synonyms=("repaglinide",)),
    _v("on_diuretic", "bool", "medication", "Is the patient taking a diuretic?",
       synonyms=("furosemide", "loop diuretic", "thiazide")),
    _v("on_nsaid", "bool", "medication", "Is the patient taking NSAIDs?", synonyms=("ibuprofen", "naproxen")),
    _v("on_multiple_antiplatelets", "bool", "medication",
       "Is the patient taking more than one antiplatelet drug?", synonyms=("dual antiplatelet", "DAPT")),
    _v("on_esa", "bool", "medication", "Is the patient receiving an erythropoiesis-stimulating agent (ESA)?"),

    # --------------------------------------------------- lifestyle / testing
    _v("intermittent_fasting", "bool", "patient", "Is the patient planning prolonged or intermittent fasting (e.g. Ramadan)?",
       synonyms=("Ramadan", "fasting")),
    _v("ketogenic_diet", "bool", "patient", "Is the patient following a ketogenic or very low-carbohydrate diet?",
       synonyms=("keto", "low-carb")),
    _v("dipstick_type", "category", "context",
       "Is the test a standard urine dipstick or an albumin-specific strip that reports an ACR?",
       values=("standard", "albumin_acr_strip")),

    # --- added from the guidelines themselves: conditions the extraction could not express
    #     (data/external/full/unmodelled.md), kept when they recur across recommendations ---
    _v("anaemia", "bool", "patient", "Does the patient have anaemia (of CKD)?", safety=False,
       synonyms=("anemia", "anaemia of CKD", "low haemoglobin")),
    _v("dialysis_modality", "category", "patient", "Is the patient on haemodialysis or peritoneal dialysis?",
       values=("haemodialysis", "peritoneal", "none"), synonyms=("HD", "PD", "in-centre haemodialysis")),
    _v("esa_resistance", "bool", "patient", "Is there ESA resistance (target Hb not reached despite high ESA doses)?"),
    _v("gout", "bool", "patient", "Has the patient had gout?"),
    _v("contrast_procedure", "bool", "patient", "Is an investigation with iodinated or gadolinium contrast planned?",
       synonyms=("contrast", "CT with contrast", "angiography", "gadolinium")),
    _v("diabetes_duration_years", "number", "patient", "How many years has the patient had diabetes?",
       unit="years", range=(0, 100)),
    _v("bmi", "number", "patient", "What is the patient's BMI?", unit="kg/m²", range=(10, 80),
       synonyms=("obesity", "body mass index")),
    _v("limited_life_expectancy", "bool", "patient", "Does the patient have very limited life expectancy?"),
    _v("genetic_ckd_suspected", "bool", "patient", "Is a rare or genetic cause of CKD known or suspected?"),
    _v("renal_artery_stenosis_suspected", "bool", "patient", "Is renal artery stenosis suspected?"),
    _v("family_history_kidney_disease", "bool", "patient",
       "Is there a family history of kidney failure, polycystic or other hereditary kidney disease?"),
    _v("secondary_hyperparathyroidism", "bool", "patient", "Does the patient have secondary hyperparathyroidism?"),
    _v("smoker", "bool", "patient", "Does the patient smoke?", synonyms=("smoking", "tobacco")),
    _v("on_lithium_or_cni", "bool", "medication",
       "Is the patient taking lithium or a calcineurin inhibitor (ciclosporin, tacrolimus)?"),
    _v("glycemic_target_met", "bool", "patient", "Is the individual glycaemic (HbA1c) target being met?"),
]}


# --------------------------------------------------------------------------- #
# Unit normalisation
# --------------------------------------------------------------------------- #
UACR_MG_G_PER_MG_MMOL = 8.84


STRICT_UNITS = {"uACR", "hba1c", "haemoglobin"}     # several real units in use: an unknown one is an error
FOREIGN_UNITS = {"mg/day", "mg/24h", "g/day", "g/24h", "mg/dl", "umol/l", "µmol/l", "ml/s"}


def _unit_key(u: str) -> str:
    """Spelling-insensitive unit key: 'mL/min per 1.73 m²' == 'mL/min/1.73m²', 'mmol/litre' == 'mmol/L'."""
    k = u.lower().replace("²", "2").replace(" per ", "/").replace(" ", "")
    for a, b in (("litre", "l"), ("liter", "l"), ("mm/hg", "mmhg")):
        k = k.replace(a, b)
    return k


def normalize(name: str, value: Any, unit: str | None = None) -> Any:
    """Convert a value to the variable's canonical unit and type.
    Raises ValueError for unknown variables, unknown units or out-of-range values."""
    var = VARIABLES.get(name)
    if var is None:
        raise ValueError(f"unknown variable: {name}")
    if var.type == "bool":
        if isinstance(value, str):
            value = value.strip().lower() in ("true", "yes", "y", "1")
        return bool(value)
    if var.type == "category":
        if value not in var.values:
            raise ValueError(f"{name}: '{value}' not in {var.values}")
        return value

    x = float(value)
    u = (unit or var.unit or "").replace(" ", "").lower()
    if name == "uACR" and u in ("mg/g", "mg/gcreatinine"):
        x = x / UACR_MG_G_PER_MG_MMOL
    elif name == "hba1c" and u == "%":
        x = (x - 2.15) * 10.929
    elif name == "haemoglobin" and u in ("g/dl",):
        x = x * 10
    elif unit and var.unit and _unit_key(unit) != _unit_key(var.unit):
        if name in STRICT_UNITS or _unit_key(unit) in FOREIGN_UNITS:
            raise ValueError(f"{name}: cannot convert unit '{unit}' to '{var.unit}'")
        # other spellings of a unit (e.g. "ml/min per 1.73 m²", "mmol/litre") are taken as the canonical unit
    if var.range and not (var.range[0] <= x <= var.range[1]):
        raise ValueError(f"{name}={x:g} outside plausible range {var.range}")
    return round(x, 2)


# --------------------------------------------------------------------------- #
# Derived variables and consistency checks
# --------------------------------------------------------------------------- #
G_BANDS = [(90, "G1"), (60, "G2"), (45, "G3a"), (30, "G3b"), (15, "G4"), (0, "G5")]
A_BANDS = [(30.0, "A3"), (3.0, "A2"), (0.0, "A1")]   # mg/mmol: A3 is >30, A2 is 3–30


def g_category(egfr: float) -> str:
    return next(c for lo, c in G_BANDS if egfr >= lo)


def a_category(uacr: float) -> str:
    if uacr > 30:
        return "A3"
    return "A2" if uacr >= 3 else "A1"


def derive(facts: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """Fill derived variables and report contradictions between stated and
    derived values (e.g. 'CKD G4' stated with eGFR 50). Returns (facts, conflicts)."""
    out, conflicts = dict(facts), []

    def put(name: str, value: Any) -> None:
        if name in facts and facts[name] != value:
            conflicts.append(f"{name}: stated {facts[name]!r} but {VARIABLES[name].derived_from} gives {value!r}")
        else:
            out[name] = value

    num = lambda k: k in facts and not isinstance(facts[k], dict)     # ranges ({"op","value"}) derive nothing
    if num("eGFR"):
        put("ckd_g_category", g_category(facts["eGFR"]))
    if num("uACR"):
        put("uacr_a_category", a_category(facts["uACR"]))
    if num("age"):
        put("age_group", "child" if facts["age"] < 18 else "adult")
    elif "age" in facts:                                               # e.g. "over 65" still says adult
        r = facts["age"]
        if r["op"] in ("gt", "ge") and r["value"] >= 18:
            put("age_group", "adult")
        elif r["op"] in ("lt", "le") and r["value"] <= 18:
            put("age_group", "child")
    if "diabetes_type" in facts:
        put("has_diabetes", facts["diabetes_type"] != "none")
    elif facts.get("has_diabetes") is False:                           # "no diabetes" also settles the type
        out["diabetes_type"] = "none"
    if "dialysis_modality" in facts:
        on = facts["dialysis_modality"] != "none"
        if "dialysis" in facts and facts["dialysis"] != on:
            conflicts.append(f"dialysis: stated {facts['dialysis']!r} but dialysis_modality is {facts['dialysis_modality']!r}")
        else:
            out["dialysis"] = on
    # logical consistency between independent facts
    if facts.get("pregnant") and facts.get("sex") == "male":
        conflicts.append("pregnant: true but sex is male")
    if facts.get("dialysis") and num("eGFR") and facts["eGFR"] >= 30:
        conflicts.append(f"dialysis: true but eGFR is {facts['eGFR']}")
    if facts.get("on_sglt2i") and facts.get("starting_sglt2i"):
        conflicts.append("on_sglt2i and starting_sglt2i are both true")
    return out, conflicts


# --------------------------------------------------------------------------- #
# Self-test
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    groups: dict[str, int] = {}
    for v in VARIABLES.values():
        groups[v.group] = groups.get(v.group, 0) + 1
        assert v.type in ("bool", "number", "category"), v.name
        assert v.type != "category" or v.values, f"{v.name}: category needs values"
        assert v.type != "number" or v.unit, f"{v.name}: number needs a unit"
        assert all(d in VARIABLES for d in v.derived_from), v.name
    print(f"{len(VARIABLES)} variables: {groups}")

    assert abs(normalize("uACR", 450, "mg/g") - 50.9) < 0.1          # GRAPH_01: UACR 450 mg/g
    assert abs(normalize("hba1c", 7.0, "%") - 53.0) < 0.1
    assert normalize("pregnant", "no") is False
    facts, conflicts = derive({"eGFR": 50.0, "ckd_g_category": "G4", "uACR": normalize("uACR", 350, "mg/g")})
    assert conflicts and facts["uacr_a_category"] == "A3", (facts, conflicts)
    facts, conflicts = derive({"eGFR": 38.0, "ckd_g_category": "G3b"})
    assert not conflicts
    for bad in [("eGFR", 900, None), ("uACR", 5, "mg/day"), ("diabetes_type", "T3", None)]:
        try:
            normalize(*bad)
            raise AssertionError(f"accepted {bad}")
        except ValueError:
            pass
    print("self-test passed")
