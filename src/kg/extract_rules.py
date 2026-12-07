"""
extract_rules.py — File 4 of the CKD GraphRAG pipeline.

Turns each recommendation (data/processed/recommendations.jsonl) into structured
rules: IF <conditions on variables.py variables> THEN <action>. An LLM served by
Ollama (default qwen2.5:7b) does the reading; this script constrains its output
with a JSON schema, validates every condition against variables.py, and asks the
model to fix any invalid output.

Rule format (one recommendation -> zero or more rules; rules are OR, conditions AND):
    {"conditions": [{"var": "eGFR", "op": "ge", "value": 20}, ...],
     "action": {"verb": "start", "target": "SGLT2i", "detail": "..."}}

Location: <project>/src/kg/extract_rules.py
Needs:    Ollama running locally with the model pulled (ollama pull qwen2.5:7b), Ollama >= 0.5
Output:   data/processed/rules.json        (all recs; resumable, saved after every rec)
          data/processed/rules_pilot_<model>.json  (pilot run on the gold recs, one file per model)

Usage (from the project root):
    python src/kg/extract_rules.py --pilot            # extract the 30 gold recs and score against data/gold/rules_gold.json
    python src/kg/extract_rules.py --pilot --model alibayram/medgemma:4b   # same pilot with another model
    python src/kg/extract_rules.py                    # extract all recs (skips ones already done)
    python src/kg/extract_rules.py --source ukka_2023 # one guideline
    python src/kg/extract_rules.py --ids nice_ng203:1.6.15 ada_2025:11.5a --show
    python src/kg/extract_rules.py --redo             # re-extract recs with status "llm"/"failed" (pilot: start over)
    python src/kg/extract_rules.py --pilot --timeout 1800   # slower machines: wait longer per answer
Both modes save after every rec and resume where they stopped.

Review workflow: open rules.json, correct a rec's rules, and set its "status" to
"reviewed". Reviewed and gold recs are never overwritten by later runs.
"""
from __future__ import annotations

import argparse
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from variables import VARIABLES, normalize  # type:ignore

REC_FILE = ROOT / "data" / "processed" / "recommendations.jsonl"
GOLD_FILE = ROOT / "data" / "gold" / "rules_gold.json"
OUT_FILE = ROOT / "data" / "processed" / "rules.json"
PILOT_DIR = ROOT / "data" / "processed"


def pilot_file(model: str) -> Path:
    """One pilot file per model, so pilots of different models can be compared side by side."""
    safe = "".join(ch if ch.isalnum() or ch in "-." else "_" for ch in model)
    return PILOT_DIR / f"rules_pilot_{safe}.json"
SCHEMA_VERSION = 1

# --------------------------------------------------------------------------- #
# Action vocabulary (shared with graph.py)
# --------------------------------------------------------------------------- #
VERBS = ("start", "continue", "avoid", "stop", "withhold", "reduce_dose", "do_not_modify",
         "monitor", "test", "refer", "target", "counsel")
TARGETS = (
    # drugs
    "SGLT2i", "ACEi_ARB", "dual_RAS_blockade", "ns_MRA", "steroidal_MRA", "GLP1_RA", "metformin", "insulin",
    "sulfonylurea", "meglitinide", "statin", "antiplatelet", "anticoagulant", "antihypertensive", "diuretic",
    "potassium_binder", "bicarbonate", "iron", "ESA", "HIF_PHI", "phosphate_binder", "vitamin_D", "NSAIDs",
    "nephrotoxins", "contrast_media",
    # lifestyle / diet
    "dietary_protein", "dietary_sodium", "dietary_potassium", "dietary_phosphate", "physical_activity",
    "weight_loss", "smoking_cessation",
    # targets
    "BP_target", "glycemic_target", "albuminuria_reduction", "haemoglobin_target",
    # tests and monitoring
    "eGFR_uACR_monitoring", "potassium_creatinine_monitoring", "ketone_monitoring", "haemoglobin_monitoring",
    "iron_status_test", "bone_mineral_test", "uACR_test", "eGFR_creatinine", "eGFR_cystatin", "measured_GFR",
    "reagent_strip", "kidney_ultrasound", "kidney_biopsy", "KFRE",
    # referral and care
    "nephrology_referral", "diabetes_team", "urology_referral", "multidisciplinary_care", "KRT_preparation",
    "sick_day_guidance", "patient_education", "other",
)
OPS_BY_TYPE = {"bool": ("eq",), "category": ("eq", "ne", "in"), "number": ("lt", "le", "gt", "ge", "eq", "between")}


# --------------------------------------------------------------------------- #
# Prompt
# --------------------------------------------------------------------------- #
def variable_catalogue() -> str:
    lines = []
    for v in VARIABLES.values():
        if v.type == "number":
            kind = f"number, {v.unit}"
        elif v.type == "category":
            kind = "one of " + "|".join(v.values)
        else:
            kind = "true|false"
        lines.append(f"- {v.name} ({kind}): {v.question}")
    return "\n".join(lines)


SYSTEM_PROMPT = """You convert clinical guideline recommendations about chronic kidney disease (CKD) into IF-THEN rules.

Output JSON: {{"rules": [ {{"conditions": [...], "action": {{...}}}} ]}}

CONDITIONS — who the rule applies to. Each condition is {{"var": <variable>, "op": <operator>, "value": <value>, "unit": <unit>}}.
- Use ONLY variables from the list below, with their exact names.
- Operators: bool variables use "eq" (value true/false). Category variables use "eq", "ne" or "in" (value is a list).
  Number variables use "lt", "le", "gt", "ge", "eq", or "between" (value [low, high], inclusive).
- Every patient already has CKD: never add a condition for having CKD.
- Only add conditions the text actually states. Do not invent thresholds.
- Copy numbers EXACTLY as written, with the unit as written ("unit": "mg/g", "mg/mmol", "mmol/L", "%", ...).
  Do not convert units yourself; use "unit": "" for non-numbers or when the text gives no unit.
  If the text gives the same threshold in two units ("≥200 mg/g (≥20 mg/mmol)"), use the first one.
- Albuminuria categories ("A2", "A3", "moderately increased") -> uacr_a_category, not uACR.
- Diabetes: "with type 2 diabetes" -> diabetes_type eq "T2"; "with diabetes" -> has_diabetes eq true;
  "without diabetes" -> diabetes_type eq "none". Use false/"none" ONLY when the text says without/not/no.
- "adults" -> age_group eq "adult". "nonpregnant" -> pregnant eq false.
- Never add conditions with value false (e.g. "on_X eq false") unless the text states that exclusion.
- Each condition in a rule must be possible at the same time (never "eq G1" AND "eq G2"; use "in" for a list).
- Exclusions ("excludes X", "not on dialysis") become negative conditions on EVERY rule (e.g. dialysis eq false).
- The section heading can carry the population (e.g. "People with type 2 dm").

RULES — how many.
- Conditions inside one rule are combined with AND.
- Alternative scenarios ("a) ... or b) ...", "and/or", "if X or if Y") become SEPARATE rules, each repeating the shared conditions.
- If one recommendation asks for several different actions, make one rule per action.
- Never output the same rule twice.
- If the text gives no action for patients (background, definitions, advice to laboratories or health systems), return {{"rules": []}}.
- A recommendation that applies to everyone with CKD has "conditions": [].

ACTION — {{"verb": <verb>, "target": <target>, "detail": <short text: dose, numbers, timing>}}.
- Verbs: {verbs}.
  start = initiate/use/offer/recommend/consider using; avoid = do not start/not recommended; stop = discontinue;
  withhold = pause temporarily; target = aim for a value (BP, protein intake); do_not_modify = keep the dose unchanged.
- Targets: {targets}.
- The strength of the recommendation ("we suggest", "consider") is stored separately: do not change the verb because of it.

VARIABLES
{catalogue}
"""

FEW_SHOT = [
    ("Source: NICE NG203 | Section: 1.1 Investigations for chronic kidney disease\n"
     "Recommendation: Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).",
     {"rules": [{"conditions": [{"var": "on_nsaid", "op": "eq", "value": True, "unit": ""}],
                 "action": {"verb": "monitor", "target": "eGFR_creatinine",
                            "detail": "GFR at least annually; also applies to calcineurin inhibitors and lithium (no variable)"}}]}),
    ("Source: KDIGO 2024 | Section: 3.7 Sodium-glucose cotransporter-2 inhibitors (SGLT2i)\n"
     "Recommendation: We recommend treating adults with CKD with an SGLT2i for the following (1A): • eGFR ≥20 ml/min "
     "per 1.73 m² with urine ACR ≥200 mg/g (≥20 mg/mmol), or • heart failure, irrespective of level of albuminuria.",
     {"rules": [{"conditions": [{"var": "age_group", "op": "eq", "value": "adult", "unit": ""},
                                {"var": "eGFR", "op": "ge", "value": 20, "unit": "ml/min per 1.73 m²"},
                                {"var": "uACR", "op": "ge", "value": 200, "unit": "mg/g"}],
                 "action": {"verb": "start", "target": "SGLT2i", "detail": ""}},
                {"conditions": [{"var": "age_group", "op": "eq", "value": "adult", "unit": ""},
                                {"var": "heart_failure", "op": "eq", "value": True, "unit": ""}],
                 "action": {"verb": "start", "target": "SGLT2i", "detail": "irrespective of albuminuria"}}]}),
    ("Source: KDIGO 2024 | Section: 1.1.1 Detection of CKD\n"
     "Recommendation: Test people at risk for and with chronic kidney disease (CKD) using both urine albumin "
     "measurement and assessment of glomerular filtration rate (GFR).",
     {"rules": [{"conditions": [], "action": {"verb": "test", "target": "uACR_test", "detail": "urine albumin measurement"}},
                {"conditions": [], "action": {"verb": "test", "target": "eGFR_creatinine", "detail": "assessment of GFR"}}]}),
    ("Source: NICE NG203 | Section: 1.4 Information and education for people with CKD\n"
     "Recommendation: Ensure healthcare professionals providing information and education programmes have specialist "
     "knowledge about CKD and the necessary skills to facilitate learning.",
     {"rules": []}),
]

SOURCE_NAMES = {"kdigo_2024": "KDIGO 2024", "ada_2024": "ADA 2024", "ada_2025": "ADA 2025",
                "nice_ng203": "NICE NG203", "ukka_2023": "UKKA 2023"}


def user_message(rec: dict) -> str:
    return (f"Source: {SOURCE_NAMES[rec['source']]} | Section: {rec['section']}\n"
            f"Recommendation: {rec['text']}")


def build_messages(rec: dict) -> list[dict]:
    msgs = [{"role": "system", "content": SYSTEM_PROMPT.format(
        verbs=", ".join(VERBS), targets=", ".join(TARGETS), catalogue=variable_catalogue())}]
    for q, a in FEW_SHOT:
        msgs.append({"role": "user", "content": q})
        msgs.append({"role": "assistant", "content": json.dumps(a, ensure_ascii=False)})
    msgs.append({"role": "user", "content": user_message(rec)})
    return msgs


def output_schema() -> dict:
    value = {"anyOf": [{"type": "number"}, {"type": "string"}, {"type": "boolean"},
                       {"type": "array", "items": {"anyOf": [{"type": "number"}, {"type": "string"}]}}]}
    cond = {"type": "object", "properties": {
        "var": {"type": "string", "enum": list(VARIABLES)},
        "op": {"type": "string", "enum": ["eq", "ne", "in", "lt", "le", "gt", "ge", "between"]},
        "value": value, "unit": {"type": "string"}}, "required": ["var", "op", "value", "unit"]}
    action = {"type": "object", "properties": {
        "verb": {"type": "string", "enum": list(VERBS)},
        "target": {"type": "string", "enum": list(TARGETS)},
        "detail": {"type": "string"}}, "required": ["verb", "target", "detail"]}
    rule = {"type": "object", "properties": {"conditions": {"type": "array", "items": cond}, "action": action},
            "required": ["conditions", "action"]}
    return {"type": "object", "properties": {"rules": {"type": "array", "items": rule}}, "required": ["rules"]}


# --------------------------------------------------------------------------- #
# Validation
# --------------------------------------------------------------------------- #
def validate(rules: Any) -> tuple[list[dict], list[str]]:
    """Return (cleaned rules, errors). Values are converted to canonical units/types."""
    errors: list[str] = []
    if not isinstance(rules, list):
        return [], ["'rules' must be a list"]
    clean: list[dict] = []
    for i, rule in enumerate(rules, 1):
        if not isinstance(rule, dict) or "action" not in rule:
            errors.append(f"rule {i}: missing action")
            continue
        act = rule["action"]
        if act.get("verb") not in VERBS:
            errors.append(f"rule {i}: unknown verb {act.get('verb')!r}")
        if act.get("target") not in TARGETS:
            errors.append(f"rule {i}: unknown target {act.get('target')!r}")
        conds, seen = [], set()
        for c in rule.get("conditions") or []:
            name, op, val = c.get("var"), c.get("op"), c.get("value")
            unit = (c.get("unit") or "").strip() or None
            var = VARIABLES.get(name)
            if var is None:
                errors.append(f"rule {i}: unknown variable {name!r}")
                continue
            if op not in OPS_BY_TYPE[var.type]:
                errors.append(f"rule {i}: operator {op!r} not allowed for {var.type} variable {name}; "
                              f"use one of {OPS_BY_TYPE[var.type]}")
                continue
            try:
                if op == "between":
                    if not (isinstance(val, list) and len(val) == 2):
                        raise ValueError("'between' needs [low, high]")
                    val = sorted(normalize(name, x, unit) for x in val)
                elif op == "in":
                    if not isinstance(val, list) or not val:
                        raise ValueError("'in' needs a non-empty list")
                    val = [normalize(name, x, unit) for x in val]
                else:
                    val = normalize(name, val, unit)
            except (ValueError, TypeError) as e:
                errors.append(f"rule {i}: {name}: {e}")
                continue
            key = (name, op, json.dumps(val))
            if key not in seen:
                seen.add(key)
                conds.append({"var": name, "op": op, "value": val})
        if not _satisfiable(conds):
            errors.append(f"rule {i}: its conditions cannot all be true at once (combine alternatives with 'in' "
                          f"or make separate rules)")
        if len(conds) > MAX_CONDITIONS:
            errors.append(f"rule {i}: {len(conds)} conditions — keep only the conditions the text states")
        new = {"conditions": conds, "action": {"verb": act.get("verb"), "target": act.get("target"),
                                               "detail": str(act.get("detail", "")).strip()}}
        unm = [str(u).strip() for u in (rule.get("unmodelled") or []) if str(u).strip()]
        if unm:
            new["unmodelled"] = unm          # conditions no variable can express: the rule is only conditional
        if any(_same_rule(new, old) for old in clean):
            continue                                     # duplicate rule (repetition loop): drop silently
        clean.append(new)
    return clean, errors


MAX_CONDITIONS = 8


def _same_rule(a: dict, b: dict) -> bool:
    key = lambda r: (sorted(json.dumps(c, sort_keys=True) for c in r["conditions"]),
                     r["action"]["verb"], r["action"]["target"])
    return key(a) == key(b)


def _satisfiable(conds: list[dict]) -> bool:
    from graph import jointly_satisfiable              # lazy: graph.py imports this module
    try:
        return jointly_satisfiable(conds, [])
    except Exception:                                   # noqa: BLE001 — never block extraction on the check itself
        return True


_WITH_DM = re.compile(r"\bwith (?:type [12] )?(?:diabetes|t[12]dm?|dm)\b|\bdiabetic kidney|type 2 dm", re.I)
_WITHOUT_DM = re.compile(r"\b(?:without|no|non-?)[ -]?(?:diabetes|diabetic|dm)\b", re.I)


def check_against_text(rec: dict, rules: list[dict]) -> list[str]:
    """Cheap checks of the rules against the recommendation's own words."""
    text = f"{rec.get('section', '')} {rec['text']}"
    errors = []
    if _WITH_DM.search(text) and not _WITHOUT_DM.search(text):
        for i, r in enumerate(rules, 1):
            for c in r["conditions"]:
                if (c["var"] == "has_diabetes" and c["value"] is False) or \
                        (c["var"] == "diabetes_type" and c["op"] == "eq" and c["value"] == "none"):
                    errors.append(f"rule {i}: the text is about people WITH diabetes, but the rule says "
                                  f"{c['var']} = {c['value']}")
    return errors


def salvage_json(raw: str) -> dict | None:
    """Recover the complete rules from an answer cut off by the length cap (usually a repetition loop)."""
    cut = raw.rfind('}}, {"conditions"')
    while cut > 0:
        try:
            return json.loads(raw[:cut + 2] + "]}")
        except json.JSONDecodeError:
            cut = raw.rfind('}}, {"conditions"', 0, cut)
    return None


# --------------------------------------------------------------------------- #
# LLM backends
# --------------------------------------------------------------------------- #
class LLMTimeout(Exception):
    pass


class Ollama:
    def __init__(self, model: str, host: str, num_ctx: int = 8192, timeout: int = 900, num_predict: int = 1200):
        self.model, self.host, self.num_ctx = model, host.rstrip("/"), num_ctx
        self.timeout, self.num_predict = timeout, num_predict

    def chat(self, messages: list[dict], schema: dict) -> str:
        body = {"model": self.model, "messages": messages, "stream": False, "format": schema,
                "keep_alive": "60m",                       # keep the model loaded between calls
                "options": {"temperature": 0, "seed": 42, "num_ctx": self.num_ctx,
                            "num_predict": self.num_predict}}  # cap output: a looping answer cannot run forever
        req = urllib.request.Request(f"{self.host}/api/chat", data=json.dumps(body).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return json.loads(r.read().decode("utf-8"))["message"]["content"]
        except (socket.timeout, TimeoutError) as e:
            raise LLMTimeout(f"no answer within {self.timeout}s") from e
        except urllib.error.URLError as e:
            if isinstance(e.reason, (socket.timeout, TimeoutError)):
                raise LLMTimeout(f"no answer within {self.timeout}s") from e
            sys.exit(f"Cannot reach Ollama at {self.host} ({e}). Is `ollama serve` running?")

    def check(self) -> None:
        try:
            with urllib.request.urlopen(f"{self.host}/api/tags", timeout=10) as r:
                names = [m["name"] for m in json.loads(r.read().decode("utf-8"))["models"]]
        except urllib.error.URLError as e:
            sys.exit(f"Cannot reach Ollama at {self.host} ({e}). Start it with `ollama serve`.")
        if not any(n == self.model or n.startswith(self.model + ":") for n in names):
            sys.exit(f"Model {self.model} not found in Ollama. Run: ollama pull {self.model}\nAvailable: {names}")


class Fake:
    """Offline stand-in used for testing the pipeline without a model: returns the
    gold rules when they exist, otherwise no rules; with noisy=True the first answer
    for each rec contains an invalid variable so the retry path is exercised."""

    def __init__(self, gold: dict, noisy: bool = False):
        self.gold, self.noisy, self.tries = gold, noisy, {}

    def chat(self, messages: list[dict], schema: dict) -> str:
        text = messages[-1]["content"] if messages[-1]["role"] == "user" else ""
        rec_text = next(m["content"] for m in reversed(messages) if m["content"].startswith("Source:"))
        rid = next((k for k, v in self.gold.items() if v.get("_text") and v["_text"] in rec_text), None)
        rules = self.gold[rid]["rules"] if rid else []
        n = self.tries.get(rec_text, 0)
        self.tries[rec_text] = n + 1
        if self.noisy and n == 0 and rules and not text.startswith("Your answer"):
            bad = json.loads(json.dumps(rules))
            bad[0]["conditions"].append({"var": "egfr_level", "op": "ge", "value": 20})
            return json.dumps({"rules": bad})
        return json.dumps({"rules": rules})

    def check(self) -> None:
        pass


# --------------------------------------------------------------------------- #
# Extraction
# --------------------------------------------------------------------------- #
def extract_one(rec: dict, llm, retries: int = 2) -> dict:
    messages = build_messages(rec)
    schema = output_schema()
    errors: list[str] = []
    raw = ""
    t0 = time.time()
    for attempt in range(retries + 1):
        try:
            raw = llm.chat(messages, schema)
        except LLMTimeout as e:
            return {"status": "failed", "rules": [], "errors": [str(e)], "raw": "", "attempts": attempt + 1,
                    "seconds": round(time.time() - t0, 1)}
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            data = salvage_json(raw)
            errors = [f"invalid JSON: {e}"] if data is None else []
        if data is not None:
            rules, errors = validate(data.get("rules"))
            errors += check_against_text(rec, rules)
            if not errors:
                return {"status": "llm", "rules": rules, "attempts": attempt + 1,
                        "seconds": round(time.time() - t0, 1)}
        messages += [{"role": "assistant", "content": raw},
                     {"role": "user", "content": "Your answer has these problems:\n- " + "\n- ".join(errors)
                      + "\nReturn the corrected JSON for the same recommendation."}]
    try:
        rules, _ = validate((json.loads(raw) if raw.strip().endswith("}") else salvage_json(raw) or {}).get("rules"))
    except (json.JSONDecodeError, AttributeError):
        rules = []                                       # e.g. output cut off by the length cap
    return {"status": "failed", "rules": rules, "errors": errors, "raw": raw, "attempts": retries + 1,
            "seconds": round(time.time() - t0, 1)}


# --------------------------------------------------------------------------- #
# Pilot scoring against gold rules
# --------------------------------------------------------------------------- #
def _same_value(a: Any, b: Any) -> bool:
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_same_value(x, y) for x, y in zip(sorted(a, key=str), sorted(b, key=str)))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return abs(a - b) <= 0.05 * max(abs(a), abs(b), 1e-9)
    return a == b


def _cond_match(p: dict, g: dict) -> bool:
    return p["var"] == g["var"] and p["op"] == g["op"] and _same_value(p["value"], g["value"])


def score_rec(pred: list[dict], gold: list[dict]) -> dict:
    """Pair predicted and gold rules (globally best pairs first: same action, most shared
    conditions, fewest extra conditions), then count condition-level TP/FP/FN."""
    def stats(p, g):
        same_act = (p["action"]["verb"], p["action"]["target"]) == (g["action"]["verb"], g["action"]["target"])
        shared = sum(any(_cond_match(pc, gc) for pc in p["conditions"]) for gc in g["conditions"])
        extra = sum(not any(_cond_match(pc, gc) for gc in g["conditions"]) for pc in p["conditions"])
        return same_act, shared, extra

    pairs = sorted(((stats(pred[i], gold[j]), i, j) for i in range(len(pred)) for j in range(len(gold))),
                   key=lambda t: (t[0][0], t[0][1] - t[0][2]), reverse=True)
    used_p, used_g = set(), set()
    tp = fp = fn = exact = actions_ok = 0
    for (same_act, shared, extra), i, j in pairs:
        if i in used_p or j in used_g:
            continue
        used_p.add(i)
        used_g.add(j)
        actions_ok += same_act
        tp += shared
        fn += len(gold[j]["conditions"]) - shared
        fp += extra
        exact += same_act and shared == len(gold[j]["conditions"]) and extra == 0
    fn += sum(len(gold[j]["conditions"]) or 1 for j in range(len(gold)) if j not in used_g)   # missed rules
    fp += sum(len(pred[i]["conditions"]) or 1 for i in range(len(pred)) if i not in used_p)   # extra rules
    return {"gold_rules": len(gold), "pred_rules": len(pred), "exact_rules": exact,
            "actions_ok": actions_ok, "tp": tp, "fp": fp, "fn": fn}


def report(scores: dict[str, dict]) -> None:
    tot = {k: sum(s[k] for s in scores.values()) for k in ("gold_rules", "pred_rules", "exact_rules", "actions_ok", "tp", "fp", "fn")}
    prec = tot["tp"] / (tot["tp"] + tot["fp"]) if tot["tp"] + tot["fp"] else 0
    rec = tot["tp"] / (tot["tp"] + tot["fn"]) if tot["tp"] + tot["fn"] else 0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
    print(f"\n{'rec':62s} gold pred exact act  cond P/R")
    for rid, s in scores.items():
        p = s["tp"] / (s["tp"] + s["fp"]) if s["tp"] + s["fp"] else 0
        r = s["tp"] / (s["tp"] + s["fn"]) if s["tp"] + s["fn"] else 1
        print(f"{rid[:62]:62s} {s['gold_rules']:4d} {s['pred_rules']:4d} {s['exact_rules']:5d} {s['actions_ok']:3d}  {p:.2f}/{r:.2f}")
    print(f"\nRULES   exact match: {tot['exact_rules']}/{tot['gold_rules']} ({tot['exact_rules']/tot['gold_rules']:.0%})   "
          f"correct action: {tot['actions_ok']}/{tot['gold_rules']}   predicted rules: {tot['pred_rules']}")
    print(f"CONDITIONS  precision {prec:.2f}  recall {rec:.2f}  F1 {f1:.2f}")


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def load_json(path: Path, default: Any) -> Any:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)                                     # atomic: a crash never leaves a half-written file


def show(rid: str, rec: dict, result: dict) -> None:
    print(f"\n[{rid}] {result['status']} ({result.get('attempts')} attempt(s), {result.get('seconds')}s)\n  {rec['text'][:220]}")
    for r in result["rules"]:
        conds = " AND ".join(f"{c['var']} {c['op']} {c['value']}" for c in r["conditions"]) or "(everyone)"
        print(f"   IF {conds}\n      THEN {r['action']['verb']} {r['action']['target']}  {r['action']['detail']}")
    for e in result.get("errors", []):
        print(f"   !! {e}")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pilot", action="store_true", help="extract only the gold recs and score them")
    ap.add_argument("--source", help="only recs from this source (e.g. ukka_2023)")
    ap.add_argument("--ids", nargs="+", help="only these rec ids")
    ap.add_argument("--limit", type=int, help="stop after N recs")
    ap.add_argument("--redo", action="store_true", help="re-extract recs whose status is 'llm' or 'failed'")
    ap.add_argument("--show", action="store_true", help="print the rules for each rec")
    ap.add_argument("--model", default="qwen2.5:7b")
    ap.add_argument("--host", default="http://localhost:11434")
    ap.add_argument("--num-ctx", type=int, default=8192)
    ap.add_argument("--timeout", type=int, default=900, help="seconds to wait for one answer")
    ap.add_argument("--num-predict", type=int, default=1200, help="max tokens per answer")
    ap.add_argument("--backend", choices=["ollama", "fake", "fake-noisy"], default="ollama",
                    help="'fake' runs without a model (for testing the script)")
    args = ap.parse_args()

    recs = {r["id"]: r for r in map(json.loads, REC_FILE.read_text(encoding="utf-8").splitlines())}
    gold = load_json(GOLD_FILE, {"recs": {}})["recs"]

    if args.backend == "ollama":
        llm = Ollama(args.model, args.host, args.num_ctx, args.timeout, args.num_predict)
    else:
        for rid, g in gold.items():
            g["_text"] = recs[rid]["text"]
        llm = Fake(gold, noisy=args.backend == "fake-noisy")
    llm.check()

    if args.pilot:
        ids = [i for i in gold if i in recs]
        prev = load_json(pilot_file(args.model), {}) if not args.redo else {}
        if prev.get("model") != args.model:
            prev = {}
        results = prev.get("results", {})
        print(f"Pilot: {len(ids)} gold recs with {args.backend} ({args.model}); "
              f"{sum(i in results for i in ids)} already done (--redo to start over)")
        for n, rid in enumerate(ids, 1):
            if rid in results:
                continue
            res = extract_one(recs[rid], llm)
            results[rid] = res
            save_json(pilot_file(args.model), {"model": args.model, "backend": args.backend, "results": results})
            print(f"  {n:2d}/{len(ids)} {rid:60s} {res['status']:6s} {res['seconds']:6.1f}s"
                  + (f"  ({res['errors'][0]})" if res["status"] == "failed" else ""))
            if args.show:
                show(rid, recs[rid], res)
        scores = {rid: score_rec(results[rid]["rules"], gold[rid]["rules"]) for rid in ids if rid in results}
        save_json(pilot_file(args.model), {"model": args.model, "backend": args.backend, "results": results, "scores": scores})
        report(scores)
        failed = [r for r, v in results.items() if v["status"] == "failed"]
        if failed:
            print(f"failed ({len(failed)}): {failed}")
        print(f"\nDetails in {pilot_file(args.model).relative_to(ROOT)}")
        return

    out = load_json(OUT_FILE, {"schema_version": SCHEMA_VERSION, "recs": {}})
    for rid, g in gold.items():                         # hand-checked rules are used as-is
        if rid in recs and out["recs"].get(rid, {}).get("status") not in ("reviewed",):
            out["recs"][rid] = {"status": "gold", "rules": validate(g["rules"])[0]}
    todo = [rid for rid, r in recs.items()
            if (not args.source or r["source"] == args.source) and (not args.ids or rid in args.ids)
            and (rid not in out["recs"] or (args.redo and out["recs"][rid]["status"] in ("llm", "failed")))]
    if args.limit:
        todo = todo[: args.limit]
    out["model"] = args.model
    print(f"{len(todo)} recs to extract with {args.model}; {len(out['recs'])} already in {OUT_FILE.name}")
    t0 = time.time()
    for n, rid in enumerate(todo, 1):
        res = extract_one(recs[rid], llm)
        out["recs"][rid] = res
        save_json(OUT_FILE, out)
        eta = (time.time() - t0) / n * (len(todo) - n)
        print(f"  {n:3d}/{len(todo)} {rid:60s} {res['status']:6s} {len(res['rules'])} rules  "
              f"{res['seconds']:5.1f}s  ETA {eta/60:4.0f} min")
        if args.show:
            show(rid, recs[rid], res)

    status: dict[str, int] = {}
    for v in out["recs"].values():
        status[v["status"]] = status.get(v["status"], 0) + 1
    n_rules = sum(len(v["rules"]) for v in out["recs"].values())
    print(f"\n{OUT_FILE.relative_to(ROOT)}: {len(out['recs'])} recs, {n_rules} rules, status {status}")
    if status.get("failed"):
        print("Recs with status 'failed' need manual rules (see their 'errors' and 'raw' fields).")


if __name__ == "__main__":
    main()