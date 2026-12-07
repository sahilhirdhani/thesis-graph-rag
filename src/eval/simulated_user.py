"""
simulated_user.py — what the simulated clinician says back when the system asks a question.

Two kinds of reply, both written as a clinician would say them (full, specific sentences, never
"The patient is diabetes"):

  * generated answers (cases without branches): the system asked about variables, and the run picks
    one value for each. `statement(var, value)` turns (var, value) into a sentence from fixed templates,
    so the reply is identical for every run and every system.
        statement("diabetes_type", "T2")  -> "The patient has type 2 diabetes."
        statement("eGFR", 25)             -> "The patient's current eGFR is 25 mL/min/1.73m²."
        statement("pregnant", False)      -> "The patient is not pregnant."

  * case branches ("If the patient has diabetes: ..."): the branch condition is rewritten ONCE by the
    LLM into a natural reply that adds nothing to the condition, checked (no new numbers), and cached in
    data/eval/simulated_replies.json, so every system and every re-run gets exactly the same reply.
    You can read and edit that file; edited replies are used as they are.

The user never sees the expected answer; the reply contains only the branch condition.

Check every variable's sentences:   python src/eval/simulated_user.py
Location: <project>/src/eval/simulated_user.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("engine", "kg")]
from variables import VARIABLES  # type:ignore

CACHE = ROOT / "data" / "eval" / "simulated_replies.json"
NO_INFO = "I don't know; no further information is available."

# --------------------------------------------------------------------------- #
# Generated answers: (var, value) -> sentence
# --------------------------------------------------------------------------- #
CATEGORY = {
    "guideline": {"KDIGO_2024": "Please follow KDIGO 2024.", "NICE_NG203": "Please follow NICE NG203.",
                  "ADA_2025": "Please follow the ADA 2025 Standards of Care.",
                  "ADA_2024": "Please follow the ADA 2024 Standards of Care.",
                  "ADA": "Please follow the ADA Standards of Care.", "UKKA_2023": "Please follow the UKKA 2023 guideline."},
    "guideline_version": {"latest": "I mean the current edition.", "ADA_2024": "I mean the 2024 edition.",
                          "ADA_2025": "I mean the 2025 edition."},
    "jurisdiction": {"UK": "The patient is managed in the UK (NICE/UKKA practice).",
                     "US": "The patient is managed in the US (ADA practice).",
                     "international": "Please answer according to international (KDIGO) practice."},
    "care_setting": {"primary_care": "The patient is managed in primary care.",
                     "specialist": "The patient is under a kidney specialist."},
    "treatment_goal": {"glycemic": "The treatment is mainly for blood glucose control.",
                       "cardio_renal_protection": "The treatment is mainly for heart and kidney protection."},
    "age_group": {"adult": "The patient is an adult.", "child": "The patient is a child."},
    "sex": {"female": "The patient is female.", "male": "The patient is male."},
    "ckd_g_category": {g: f"The patient has CKD stage {g}." for g in ("G1", "G2", "G3a", "G3b", "G4", "G5")},
    "uacr_a_category": {a: f"The albuminuria category is {a}." for a in ("A1", "A2", "A3")},
    "egfr_method": {"creatinine": "The eGFR was estimated from creatinine alone.",
                    "creatinine_cystatin": "The eGFR was estimated from creatinine and cystatin C together.",
                    "measured": "The GFR was measured directly."},
    "primary_kidney_disease": {"diabetic": "The kidney disease is due to diabetes.",
                               "hypertensive": "The kidney disease is due to hypertension.",
                               "glomerular": "The patient has a glomerular disease.",
                               "ADPKD": "The patient has autosomal dominant polycystic kidney disease.",
                               "other": "The kidney disease has another specific cause.",
                               "unknown": "The cause of the kidney disease is not known."},
    "diabetes_type": {"none": "The patient does not have diabetes.", "T1": "The patient has type 1 diabetes.",
                      "T2": "The patient has type 2 diabetes."},
    "dipstick_type": {"standard": "It is a standard urine dipstick.",
                      "albumin_acr_strip": "It is an albumin-specific strip that reports an ACR."},
    "dialysis_modality": {"haemodialysis": "The patient is on haemodialysis.",
                          "peritoneal": "The patient is on peritoneal dialysis.",
                          "none": "The patient is not on dialysis."},
}

# booleans whose question does not follow a regular pattern: (yes sentence, no sentence)
BOOL = {
    "starting_rasi": ("An ACE inhibitor/ARB is being started (or its dose increased) now.",
                      "No ACE inhibitor/ARB is being started or increased now."),
    "starting_sglt2i": ("An SGLT2 inhibitor is being started now.", "No SGLT2 inhibitor is being started now."),
    "sglt2i_unsuitable": ("An SGLT2 inhibitor is unsuitable or not tolerated for this patient.",
                          "An SGLT2 inhibitor is suitable and tolerated."),
    "rasi_max_tolerated": ("The ACE inhibitor/ARB is at the maximum tolerated dose.",
                           "The ACE inhibitor/ARB is not yet at the maximum tolerated dose."),
    "albuminuria_persistent": ("The albuminuria is persistent despite current treatment.",
                               "The albuminuria is not persistent."),
    "resistant_hypertension": ("Blood pressure is poorly controlled despite several antihypertensives.",
                               "Blood pressure is not resistant to treatment."),
    "hyperkalemia_uncontrolled": ("The hyperkalaemia is uncontrolled despite medical treatment.",
                                  "The hyperkalaemia is controlled."),
    "surgery_planned": ("Surgery (or an elective procedure) is planned.", "No surgery or procedure is planned."),
    "contrast_procedure": ("An investigation with iodinated or gadolinium contrast is planned.",
                           "No contrast investigation is planned."),
    "glycemic_target_met": ("The individual HbA1c target is being met.", "The individual HbA1c target is not being met."),
    "genetic_ckd_suspected": ("A rare or genetic cause of CKD is suspected.", "No rare or genetic cause of CKD is suspected."),
    "renal_artery_stenosis_suspected": ("Renal artery stenosis is suspected.", "Renal artery stenosis is not suspected."),
    "gfr_decision_critical": ("Yes, a more accurate GFR would change a decision such as dosing or referral.",
                              "No, a more accurate GFR would not change any decision."),
    "genital_infection": ("The patient has (recurrent) mycotic genital infections.",
                          "The patient has no mycotic genital infections."),
    "smoker": ("The patient smokes.", "The patient does not smoke."),
    "on_sglt2i": ("The patient is already taking an SGLT2 inhibitor.", "The patient is not taking an SGLT2 inhibitor."),
    "childbearing_potential": ("The patient is of childbearing potential.", "The patient is not of childbearing potential."),
    "uacr_increasing": ("The patient's ACR has been rising over time.", "The patient's ACR has not been rising."),
    "egfr_rapid_decline": ("The patient has had a rapid, sustained decline in eGFR.",
                           "The patient's eGFR has not been declining rapidly."),
    "family_history_kidney_disease": ("There is a family history of kidney failure or hereditary kidney disease.",
                                      "There is no family history of kidney disease."),
    "hyperkalemia_reversible_cause": ("There is a reversible cause of the high potassium.",
                                      "There is no reversible cause of the high potassium."),
    "esa_resistance": ("There is ESA resistance: the target haemoglobin is not reached despite high ESA doses.",
                       "There is no ESA resistance."),
    "urinary_outflow_obstruction": ("There is urinary outflow obstruction.", "There is no urinary outflow obstruction."),
    "dka_episode": ("The patient has developed diabetic ketoacidosis.", "The patient has not developed diabetic ketoacidosis."),
    "aki_history": ("The patient has had an episode of acute kidney injury.", "The patient has never had acute kidney injury."),
    "gout": ("The patient has had gout.", "The patient has never had gout."),
    "acute_decompensated_hf": ("The patient is admitted with acute decompensated heart failure.",
                               "The patient does not have acute decompensated heart failure."),
}

NUMBER = {
    "age": "The patient is {v} years old.",
    "creatinine_rise_pct": "Serum creatinine has risen by {v}% from baseline.",
    "egfr_drop_pct": "The eGFR has fallen by {v}% from baseline.",
    "diabetes_duration_years": "The patient has had diabetes for {v} years.",
}


def _clean(text: str) -> str:
    text = re.sub(r"\s*\((e\.g\.|eg)[^)]*\)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def _bool_sentence(var: str, value: bool) -> str:
    if var in BOOL:
        return BOOL[var][0 if value else 1]
    q = _clean(VARIABLES[var].question).rstrip("?")
    pats = [
        (r"^Is the patient (.+)$", "The patient is {x}.", "The patient is not {x}."),
        (r"^Does the patient have (.+)$", "The patient has {x}.", "The patient does not have {x}."),
        (r"^Has the patient had (.+)$", "The patient has had {x}.", "The patient has not had {x}."),
        (r"^Is there (.+)$", "There is {x}.", "There is no {x}."),
    ]
    for pat, yes, no in pats:
        m = re.match(pat, q)
        if m:
            x = m.group(1)
            if not value and pat.startswith("^Is there"):
                x = re.sub(r"^(a|an)\s+", "", x)
            return (yes if value else no).format(x=x)
    raise KeyError(f"no sentence template for boolean variable {var!r} ({q!r})")


def _number_sentence(var: str, value) -> str:
    v = VARIABLES[var]
    shown = f"{value:g}"
    if var in NUMBER:
        return NUMBER[var].format(v=shown)
    unit = v.unit or ""
    val = f"{shown}%" if unit == "%" else f"{shown} {unit}".strip()
    q = _clean(v.question).rstrip("?")
    m = re.match(r"^What is the (.+)$", q)
    if not m:
        raise KeyError(f"no sentence template for number variable {var!r} ({q!r})")
    subject = m.group(1)
    return f"The {subject} is {val}."


def statement(var: str, value) -> str:
    """One clinician sentence stating `var = value`."""
    v = VARIABLES[var]
    if isinstance(value, dict):                                  # a range
        if var in NUMBER:
            word = {"lt": "less than", "le": "at most", "gt": "more than", "ge": "at least"}[value["op"]]
            return NUMBER[var].format(v=f"{word} {value['value']:g}")
        sym = {"lt": "below", "le": "at most", "gt": "above", "ge": "at least"}[value["op"]]
        return _number_sentence(var, value["value"]).replace(" is ", f" is {sym} ", 1)
    if v.type == "bool":
        return _bool_sentence(var, bool(value))
    if v.type == "category":
        if var in CATEGORY and value in CATEGORY[var]:
            return CATEGORY[var][value]
        return f"{_clean(v.question).rstrip('?')}: {value}."
    return _number_sentence(var, value)


def reply_for(combo: list[tuple[str, object]]) -> str:
    """The simulated reply to a question about several variables."""
    return " ".join(statement(v, val) for v, val in combo)


# --------------------------------------------------------------------------- #
# Case branches: condition -> natural reply (LLM once, cached)
# --------------------------------------------------------------------------- #
REWRITE_SYSTEM = """You play a clinician who has just been asked a clarifying question about their patient.
Rewrite the given CONDITION as your reply: one or two plain sentences, first person or about "the patient".
Say exactly what the condition says and NOTHING more: no new numbers, diagnoses, drugs or reasons, no advice.
Keep every number and unit as written. Return JSON {"reply": "..."}."""

REWRITE_EXAMPLES = [
    ("Question asked by the system: Is she pregnant or planning a pregnancy?\n"
     "Case question: Can my patient with CKD take an ACE inhibitor?\nCONDITION: If pregnant",
     {"reply": "Yes, she is pregnant."}),
    ("Question asked by the system: What is the eGFR?\nCase question: Should metformin be continued?\n"
     "CONDITION: If eGFR < 30 and the patient has type 2 diabetes",
     {"reply": "Her eGFR is below 30, and she has type 2 diabetes."}),
    ("Question asked by the system: (any)\nCase question: Is finerenone suitable here?\n"
     "CONDITION: If no diabetes",
     {"reply": "The patient does not have diabetes."}),
]


def _condition(key: str) -> str:
    return re.sub(r"^\s*if\s+", "", key, flags=re.I).strip().rstrip(":.")


def fallback_reply(key: str) -> str:
    """Without an LLM: the condition as a plain statement ('If eGFR < 30' -> 'For this patient: eGFR < 30.')."""
    cond = _condition(key)
    cond = re.sub(r"^(the )?patient\s+", "The patient ", cond, flags=re.I)
    if cond.startswith("The patient "):
        return cond + "."
    m = re.match(r"^([A-Za-z][\w\-/ ]*?)\s*(<=|>=|[<>≥≤=])\s*(.+)$", cond)
    if m and not re.search(r"\b(and|or)\b|,", m.group(3)):   # "HbA1c <58 mmol/mol" -> "The patient's HbA1c is below 58 mmol/mol."
        word = {"<": "below", ">": "above", "≥": "at least", ">=": "at least", "≤": "at most", "<=": "at most",
                "=": ""}[m.group(2)]
        return f"The patient's {m.group(1)} is {word + ' ' if word else ''}{m.group(3)}."
    return f"For this patient: {cond}."


def _numbers(text: str) -> set[str]:
    return set(re.findall(r"\d+(?:\.\d+)?", text))


def _load() -> dict:
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding="utf-8"))
    return {}


def branch_reply(llm, case: dict, key: str) -> str:
    """The cached natural reply for one branch of a case; written by the LLM on first use."""
    cache = _load()
    ck = f"{case['case_id']} || {key}"
    if ck in cache:
        return cache[ck]["reply"]
    reply, how = fallback_reply(key), "fallback"
    if llm is not None:
        msgs = [{"role": "system", "content": REWRITE_SYSTEM}]
        for q, a in REWRITE_EXAMPLES:
            msgs += [{"role": "user", "content": q}, {"role": "assistant", "content": json.dumps(a)}]
        msgs.append({"role": "user", "content": f"Question asked by the system: (any)\nCase question: {case['query']}\n"
                                                f"CONDITION: {key}"})
        try:
            out = llm.chat_json(msgs, {"type": "object", "properties": {"reply": {"type": "string"}},
                                       "required": ["reply"]}, num_predict=120).get("reply", "").strip()
        except Exception:                                  # noqa: BLE001 — fall back to the template
            out = ""
        # accept only a short reply that adds no number the condition does not have
        if out and len(out) < 300 and _numbers(out) <= _numbers(key):
            reply, how = out, "llm"
    cache[ck] = {"case_id": case["case_id"], "branch": key, "reply": reply, "how": how}
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")
    return reply


# --------------------------------------------------------------------------- #
# Self-check: a sentence for every variable and value
# --------------------------------------------------------------------------- #
def _samples(var: str) -> list:
    v = VARIABLES[var]
    if v.type == "bool":
        return [True, False]
    if v.type == "category":
        return [x for x in v.values if x != "any"]
    lo, hi = v.range or (0, 100)
    return [round((lo + hi) / 3, 1), {"op": "lt", "value": round((lo + hi) / 2, 1)}]


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    bad = 0
    for name in VARIABLES:
        for val in _samples(name):
            try:
                print(f"{name:32s} {str(val):28s} -> {statement(name, val)}")
            except KeyError as e:
                bad += 1
                print(f"{name:32s} {str(val):28s} !! {e}")
    print(f"\n{len(VARIABLES)} variables, {bad} without a sentence")
