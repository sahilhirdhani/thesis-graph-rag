"""
evaluator.py — File 7 of the CKD GraphRAG pipeline (no LLM).

Given what is known about a case (facts) and a focus (the part of the graph that
is about the question), decides for every rule whether it APPLIES, is EXCLUDED,
or is POSSIBLE (cannot be decided yet because a fact is missing). From that it
reports the active and potential conflicts, the guidelines that cover the case
while another is silent, edition differences, and a readable decision trace.

Three-valued logic
    a condition is TRUE  if every value the facts allow satisfies it,
                   FALSE if no allowed value satisfies it,
                   UNKNOWN otherwise (the fact is missing or only known roughly,
                   e.g. "CKD G3b" tells us eGFR is 30–44 but not whether it is >= 40)
    a rule APPLIES if all its conditions are TRUE, is EXCLUDED if any is FALSE,
    otherwise it is POSSIBLE and its UNKNOWN variables are what is missing.

Location: <project>/src/engine/evaluator.py
Self-test: python src/engine/evaluator.py      (needs data/processed/kg.json)
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src" / "kg"))
import graph as kg  # noqa: E402
from variables import VARIABLES, derive  # noqa: E402

SOURCE_LABEL = {"kdigo_2024": "KDIGO 2024", "ada_2024": "ADA 2024", "ada_2025": "ADA 2025",
                "nice_ng203": "NICE NG203", "ukka_2023": "UKKA 2023"}
GUIDELINE_TO_SOURCES = {"KDIGO_2024": {"kdigo_2024"}, "NICE_NG203": {"nice_ng203"}, "UKKA_2023": {"ukka_2023"},
                        "ADA_2025": {"ada_2025"}, "ADA_2024": {"ada_2024"}, "ADA": {"ada_2025", "ada_2024"}}
JURISDICTION_TO_SOURCES = {"UK": {"nice_ng203", "ukka_2023"}, "US": {"ada_2025"}, "international": {"kdigo_2024"}}
ALL_CURRENT = {"kdigo_2024", "nice_ng203", "ukka_2023", "ada_2025"}
POSITIVE_VERBS = {"start", "continue", "target", "do_not_modify"}
NEGATIVE_VERBS = {"avoid", "stop", "withhold", "reduce_dose"}

APPLIES, POSSIBLE, EXCLUDED = "applies", "possible", "excluded"
CONDITIONAL = "conditional"      # would apply, but also needs a condition no variable can express (unmodelled)


# --------------------------------------------------------------------------- #
# Graph access
# --------------------------------------------------------------------------- #
@dataclass
class RuleView:
    id: str
    rec_id: str
    source: str
    conditions: list[dict]
    verb: str
    target: str
    detail: str
    rec: dict
    unmodelled: list = field(default_factory=list)


class Graph:
    """Read-only view of kg.json with the indexes the evaluator needs."""

    def __init__(self, G=None):
        self.G = G if G is not None else kg.load_snapshot()
        self.rules: dict[str, RuleView] = {}
        self.by_target: dict[str, list[str]] = {}
        self.by_rec: dict[str, list[str]] = {}
        stale: dict[str, int] = {}
        for n, d in self.G.nodes(data=True):
            if d.get("label") != "Rule":
                continue
            succ = [self.G.nodes[t] for t in self.G.successors(n)]
            act = next(s for s in succ if s["label"] == "Action")
            conds = [{"var": s["var"], "op": s["op"], "value": s["value"]} for s in succ if s["label"] == "Condition"]
            unknown = [c["var"] for c in conds if c["var"] not in VARIABLES]
            if unknown:                       # kg.json built with an older variable list
                for v in unknown:
                    stale[v] = stale.get(v, 0) + 1
                continue
            rv = RuleView(n, d["rec_id"], d["source"], conds, act["verb"], act["target"], act["detail"],
                          self.G.nodes[f"rec:{d['rec_id']}"], list(d.get("unmodelled") or []))
            self.rules[n] = rv
            self.by_target.setdefault(rv.target, []).append(n)
            self.by_rec.setdefault(rv.rec_id, []).append(n)
        if stale:
            print(f"[warning] kg.json is out of date: skipped rules that use variables no longer defined "
                  f"({', '.join(f'{v} x{k}' for v, k in sorted(stale.items()))}). Rebuild it: "
                  f"python src/kg/apply_reviews.py --force && python src/kg/graph.py", file=sys.stderr)
        self.conflicts = [(u, v, d) for u, v, d in self.G.edges(data=True) if d.get("type") == "CONFLICTS_WITH"
                          and u in self.rules and v in self.rules]
        self.supersedes = [(u[4:], v[4:], d) for u, v, d in self.G.edges(data=True) if d.get("type") == "SUPERSEDES"]

    def chunks_for(self, rec_id: str) -> list[dict]:
        node = f"rec:{rec_id}"
        # the snapshot (node-link JSON) uses "id" for the node key, so rebuild the chunk id from it
        return [{**self.G.nodes[u], "id": u.split(":", 1)[1]}
                for u, _, d in self.G.in_edges(node, data=True) if d.get("type") == "EXPLAINS"]


# --------------------------------------------------------------------------- #
# Three-valued condition evaluation
# --------------------------------------------------------------------------- #
INF = float("inf")
_G_LOW = {c: lo for lo, c in kg.G_BANDS}
_G_ORDER = ["G5", "G4", "G3b", "G3a", "G2", "G1"]


def _fact_constraint(var: str, facts: dict):
    """What the facts say about `var`: an exact value, a range implied by a category,
    or None if nothing is known."""
    v = VARIABLES[var]
    if var in facts:
        x = facts[var]
        if isinstance(x, dict):                     # a range answer, e.g. "eGFR below 30" -> {"op": "lt", "value": 30}
            return kg._constraint(var, x["op"], x["value"])
        return ("interval", x, True, x, True) if v.type == "number" else ("set", {x})
    if var == "eGFR" and "ckd_g_category" in facts:
        i = _G_ORDER.index(facts["ckd_g_category"])
        hi = _G_LOW[_G_ORDER[i + 1]] if i + 1 < len(_G_ORDER) else INF
        return ("interval", _G_LOW[facts["ckd_g_category"]], True, hi, False)
    if var == "uACR" and "uacr_a_category" in facts:
        lo, hi = kg._A_BOUNDS[facts["uacr_a_category"]]
        return ("interval", lo, True, hi, False)
    if var == "age" and "age_group" in facts:
        return ("interval", 18, True, INF, False) if facts["age_group"] == "adult" else ("interval", 0, True, 18, False)
    if var == "diabetes_type" and "has_diabetes" in facts:
        return ("set", {"T1", "T2"} if facts["has_diabetes"] else {"none"})
    return None


def bounds(x) -> tuple[float, float]:
    """(lowest, highest) possible value of a numeric fact that may be a range."""
    if isinstance(x, dict):
        op, v = x["op"], x["value"]
        if op in ("lt", "le"):
            return -INF, v
        if op in ("gt", "ge"):
            return v, INF
        if op == "between":
            return v[0], v[1]
        return v, v
    return x, x


def eval_condition(cond: dict, facts: dict) -> tuple[bool | None, str]:
    """Return (TRUE/FALSE/None, the variable to ask about if None)."""
    var, op, val = kg._canonical(cond)
    ask = cond["var"] if cond["var"] in ("age_group",) else var
    C = kg._constraint(var, op, val)
    F = _fact_constraint(var, facts)
    if F is None:
        return None, ask
    both = kg._intersect(F, C)
    if both is None:
        return False, ask
    if both == F or (F[0] == "set" and F[1] <= C[1]):
        return True, ask
    return None, ask


# --------------------------------------------------------------------------- #
# Evaluation
# --------------------------------------------------------------------------- #
def _is_default(c: dict) -> bool:
    """A condition on a variable's default value (age_group = adult). Being an adult is the normal case,
    so meeting it — stated or assumed — does not put the case 'inside' a rule. The default is always
    applied when age is not stated (see evaluate()); age is not asked unless the facts contradict."""
    d = VARIABLES[c["var"]].default
    return d is not None and c["op"] in ("eq", "in") and c["value"] in (d, [d])


@dataclass
class RuleResult:
    rule: RuleView
    status: str
    checks: list[tuple[dict, bool | None]]
    missing: list[str]
    assumed: frozenset = frozenset()          # variables filled by defaults, not by the user
    on_topic: bool = False                    # a positive rule on an intervention the question asks about

    @property
    def engaged(self) -> bool:
        """At least one condition already holds (or the rule has none): the case is
        already 'inside' this rule, so its missing facts are real gaps. A POSSIBLE rule
        with nothing satisfied yet is dormant (e.g. 'stop SGLT2i in DKA' when DKA was
        never mentioned)."""
        return not self.checks or self.on_topic or any(ok is True and c["var"] not in self.assumed and not _is_default(c)
                                      for c, ok in self.checks)

    def polarity(self, var: str) -> str:
        """'negative' if the missing fact is an exclusion (X = false, X != value), else 'positive'."""
        for c, ok in self.checks:
            if ok is None and (c["var"] == var or kg._canonical(c)[0] == var):
                return "negative" if (c["op"] == "ne" or c["value"] is False) else "positive"
        return "positive"


@dataclass
class Evaluation:
    facts: dict
    scope: set[str]
    assumptions: list[str]
    input_conflicts: list[str]
    results: dict[str, RuleResult]
    conflicts: list[dict] = field(default_factory=list)
    gaps: list[dict] = field(default_factory=list)
    version_diffs: list[dict] = field(default_factory=list)
    user_facts: dict = field(default_factory=dict)     # facts as given, before defaults/assumptions
    targets: frozenset = frozenset()                    # interventions the question asks about
    focus: set | None = None
    assumed_vars: frozenset = frozenset()

    def by_status(self, status: str) -> list[RuleResult]:
        return [r for r in self.results.values() if r.status == status]

    @property
    def missing(self) -> dict[str, list[str]]:
        """variable -> ids of POSSIBLE rules that depend on it."""
        out: dict[str, list[str]] = {}
        for r in self.by_status(POSSIBLE):
            for v in r.missing:
                out.setdefault(v, []).append(r.rule.id)
        return out

    def missing_detail(self) -> dict[str, list[dict]]:
        """variable -> [{rule, engaged, polarity}] for every POSSIBLE rule that needs it."""
        out: dict[str, list[dict]] = {}
        for r in self.by_status(POSSIBLE):
            for v in r.missing:
                out.setdefault(v, []).append({"rule": r.rule.id, "engaged": r.engaged, "polarity": r.polarity(v)})
        return out


def scope_for(facts: dict) -> set[str]:
    """Which guidelines are in play: a named guideline wins, then jurisdiction, else all current ones."""
    g = facts.get("guideline")
    if g and g != "any":
        if g == "ADA" and facts.get("guideline_version") in ("latest", "ADA_2025"):
            return {"ada_2025"}
        if g == "ADA" and facts.get("guideline_version") == "ADA_2024":
            return {"ada_2024"}
        return set(GUIDELINE_TO_SOURCES[g])
    if facts.get("jurisdiction"):
        return set(JURISDICTION_TO_SOURCES[facts["jurisdiction"]])
    return set(ALL_CURRENT)


def evaluate(graph: Graph, facts: dict, focus: set[str] | None = None,
             assume: dict | None = None, assume_notes: list[str] | None = None,
             targets: set[str] | None = None) -> Evaluation:
    """Evaluate the focus rules (default: all rules in scope) against the facts.
    `assume` adds facts that were not stated (e.g. exclusions the planner assumes absent);
    like defaults, assumed facts can make a condition true but never make a rule 'engaged'.
    `targets`: the interventions the question asks about. Positive rules on them are engaged
    (their missing facts are real gaps); negative ones (avoid/stop/...) still need a stated fact."""
    user_facts = dict(facts)
    facts, input_conflicts = derive(dict(facts))
    scope = scope_for(facts)
    rule_ids = [r for r in (focus if focus is not None else graph.rules) if graph.rules[r].source in scope]

    # defaults (adult) always apply when not stated. Age is never asked just because child-specific
    # rules exist; it comes up only through a contradiction (e.g. "adult" but age 16) or when the
    # user says the patient is a child (then age_group = child is a stated fact).
    assumptions, assumed_vars = list(assume_notes or []), set()
    for name, val in (assume or {}).items():
        if name not in facts:
            facts[name] = val
            assumed_vars.add(name)
    for name, var in VARIABLES.items():
        if var.default is None or name in facts or (name == "age_group" and "age" in facts):
            continue
        facts[name] = var.default
        assumed_vars.add(name)
        depends = any(c["var"] == name and c["value"] != var.default and c["value"] != [var.default]
                      or (name == "age_group" and c["var"] == "age" and c["op"] in ("lt", "le") and c["value"] <= 18)
                      for r in rule_ids for c in graph.rules[r].conditions)
        if depends:
            assumptions.append(f"{name} = {var.default} (assumed: not stated; some guidance differs for "
                               f"{'children' if name == 'age_group' else 'other values'} — say so if it applies)")
    facts, more = derive(facts)
    input_conflicts = list(dict.fromkeys(input_conflicts + more))

    results = {}
    for rid in rule_ids:
        rv = graph.rules[rid]
        checks, missing, status = [], [], APPLIES
        for c in rv.conditions:
            ok, ask = eval_condition(c, facts)
            checks.append((c, ok))
            if ok is False:
                status = EXCLUDED
            elif ok is None:
                missing.append(ask)
        if status != EXCLUDED and missing:
            status = POSSIBLE
        if status != EXCLUDED and rv.unmodelled:
            status = CONDITIONAL        # never 'applies' on its own; nothing to ask (no variable for it)
        results[rid] = RuleResult(rv, status, checks, sorted(set(missing)) if status == POSSIBLE else [],
                                  frozenset(assumed_vars), on_topic=_on_topic(rv, checks, facts, targets))

    ev = Evaluation(facts, scope, assumptions, input_conflicts, results,
                    user_facts=user_facts, focus=focus, assumed_vars=frozenset(assumed_vars),
                    targets=frozenset(targets or ()))
    _conflicts(graph, ev)
    _gaps(ev)
    _versions(graph, ev)
    return ev


ON_VAR = {"SGLT2i": "on_sglt2i", "ACEi_ARB": "on_rasi", "ns_MRA": "on_ns_mra", "GLP1_RA": "on_glp1ra",
          "metformin": "on_metformin", "insulin": "on_insulin", "sulfonylurea": "on_sulfonylurea",
          "meglitinide": "on_meglitinide", "diuretic": "on_diuretic", "ESA": "on_esa"}


STARTING_VAR = {"SGLT2i": "starting_sglt2i", "ACEi_ARB": "starting_rasi"}


def _on_topic(rv: RuleView, checks: list, facts: dict, targets: set[str] | None) -> bool:
    """A positive rule on an intervention the question asks about counts as engaged, except
    - rules about a treatment situation nobody mentioned (needs on_X / starting_X = true, still unknown):
      'continue ACEi if creatinine rises <30%' is not a gap when the question is whether to start one;
    - 'start X' rules when the patient is already on X."""
    if not targets or rv.target not in targets or rv.verb in NEGATIVE_VERBS:
        return False
    if any(ok is None and VARIABLES[c["var"]].group == "medication" and c["value"] is True for c, ok in checks):
        return False
    already = facts.get(ON_VAR.get(rv.target, "")) is True or facts.get(STARTING_VAR.get(rv.target, "")) is True
    return not (rv.verb == "start" and already)       # whether to start is settled once it is being taken/started


def _conflicts(graph: Graph, ev: Evaluation) -> None:
    seen = set()
    for a, b, d in graph.conflicts:
        ra, rb = ev.results.get(a), ev.results.get(b)
        if not ra or not rb or EXCLUDED in (ra.status, rb.status):
            continue
        key = (d["conflict_type"], *sorted((ra.rule.rec_id, rb.rule.rec_id)))
        if key in seen:
            continue
        seen.add(key)
        active = ra.status == rb.status == APPLIES
        ev.conflicts.append({"type": d["conflict_type"], "kind": d.get("kind", "disagreement"),
                             "target": d["intervention"], "active": active,
                             "a": a, "b": b, "same_source": d["same_source"],
                             "missing": sorted(set(ra.missing) | set(rb.missing))})


def _gaps(ev: Evaluation) -> None:
    """A guideline recommends something for this case while another guideline in scope
    has rules on the same intervention but none of them can apply."""
    by_target: dict[str, dict[str, list[RuleResult]]] = {}
    for r in ev.results.values():
        if r.rule.verb in POSITIVE_VERBS:
            by_target.setdefault(r.rule.target, {}).setdefault(r.rule.source, []).append(r)
    for target, per_source in by_target.items():
        covering = {s for s, rs in per_source.items() if any(r.status != EXCLUDED for r in rs)}
        silent = {s for s, rs in per_source.items() if all(r.status == EXCLUDED for r in rs)}
        if covering and silent:
            ev.gaps.append({"target": target, "covered_by": sorted(covering), "not_covered_by": sorted(silent),
                            "missing": sorted({v for s in covering for r in per_source[s] for v in r.missing})})


def _versions(graph: Graph, ev: Evaluation) -> None:
    if not {"ada_2024", "ada_2025"} <= ev.scope:
        return
    for new, old, d in graph.supersedes:
        if not (d.get("rules_changed") or d.get("grade_changed")):
            continue
        rules_new = [ev.results[r] for r in graph.by_rec.get(new, []) if r in ev.results]
        rules_old = [ev.results[r] for r in graph.by_rec.get(old, []) if r in ev.results]
        if any(r.status != EXCLUDED for r in rules_new + rules_old):
            ev.version_diffs.append({"new": new, "old": old, "grade_new": graph.G.nodes[f"rec:{new}"]["grade_raw"],
                                     "grade_old": graph.G.nodes[f"rec:{old}"]["grade_raw"],
                                     "rules_changed": d.get("rules_changed"), "grade_changed": d.get("grade_changed")})


# --------------------------------------------------------------------------- #
# Focus: the part of the graph a question is about
# --------------------------------------------------------------------------- #
def select_focus(graph: Graph, seed_recs: list[str], targets: set[str] | None = None) -> set[str]:
    """Rules of the retrieved recommendations, plus every rule (any guideline) on the same
    interventions, plus rules that conflict with those. `targets` (from the query) narrows
    the interventions; without it the seeds' own targets are used."""
    seed_rules = {r for rec in seed_recs for r in graph.by_rec.get(rec, [])}
    if targets is None:
        targets = {graph.rules[r].target for r in seed_rules}
    focus = {r for r in seed_rules if not targets or graph.rules[r].target in targets}
    for t in targets:
        focus |= set(graph.by_target.get(t, []))
    for a, b, _ in graph.conflicts:
        if a in focus or b in focus:
            focus |= {a, b}
    return focus


def sibling_rules(graph: Graph, focus: set[str]) -> set[str]:
    """The other rules of the recommendations in focus. One recommendation often says "do X; but if Y,
    do Z / monitor W instead" — when such a rule applies to the patient it belongs in the answer, even
    though its action is not the one asked about. Siblings are only reported when they APPLY; they never
    drive clarifying questions (their missing facts are about a different action)."""
    out = set()
    for rec in {graph.rules[r].rec_id for r in focus}:
        out |= set(graph.by_rec.get(rec, []))
    return out - focus


def add_applying_siblings(graph: Graph, ev: Evaluation, focus: set[str]) -> set[str]:
    """Add the sibling rules that apply to `ev` (in place); returns their ids."""
    sib = sibling_rules(graph, focus)
    if not sib:
        return set()
    e2 = evaluate(graph, ev.user_facts, sib)
    added = {rid for rid, r in e2.results.items() if r.status == APPLIES}
    for rid in added:
        ev.results[rid] = e2.results[rid]
    return added


# --------------------------------------------------------------------------- #
# Decision trace (used for the explanation)
# --------------------------------------------------------------------------- #
def _fmt_cond(c: dict) -> str:
    sym = {"eq": "=", "ne": "≠", "lt": "<", "le": "≤", "gt": ">", "ge": "≥", "in": "in", "between": "between"}[c["op"]]
    unit = VARIABLES[c["var"]].unit or ""
    val = c["value"]
    if c["op"] == "between":
        val = f"{val[0]}–{val[1]}"
    return f"{c['var']} {sym} {val}{(' ' + unit) if unit and c['op'] != 'eq' else ''}".strip()


TARGET_LABEL = {
    "SGLT2i": "an SGLT2 inhibitor", "ACEi_ARB": "an ACE inhibitor or ARB",
    "dual_RAS_blockade": "combining an ACE inhibitor with an ARB (dual RAS blockade)",
    "ns_MRA": "finerenone (a nonsteroidal MRA)", "steroidal_MRA": "a steroidal MRA (spironolactone/eplerenone)",
    "GLP1_RA": "a GLP-1 receptor agonist", "metformin": "metformin", "insulin": "insulin",
    "sulfonylurea": "a sulfonylurea", "meglitinide": "a meglitinide", "statin": "a statin",
    "antiplatelet": "antiplatelet therapy", "anticoagulant": "an anticoagulant",
    "antihypertensive": "antihypertensive treatment", "diuretic": "a diuretic",
    "potassium_binder": "a potassium binder", "bicarbonate": "oral sodium bicarbonate", "iron": "iron therapy",
    "ESA": "an erythropoiesis-stimulating agent (ESA)", "HIF_PHI": "a HIF prolyl-hydroxylase inhibitor",
    "phosphate_binder": "a phosphate binder", "vitamin_D": "vitamin D supplements", "NSAIDs": "NSAIDs",
    "nephrotoxins": "nephrotoxic drugs", "contrast_media": "contrast media",
    "dietary_protein": "dietary protein intake", "dietary_sodium": "dietary sodium (salt) intake",
    "dietary_potassium": "dietary potassium intake", "dietary_phosphate": "dietary phosphate intake",
    "physical_activity": "physical activity", "weight_loss": "weight loss", "smoking_cessation": "stopping smoking",
    "BP_target": "the blood pressure target", "glycemic_target": "the glycaemic (HbA1c) target",
    "albuminuria_reduction": "reducing albuminuria", "haemoglobin_target": "the haemoglobin target",
    "eGFR_uACR_monitoring": "monitoring eGFR and ACR", "potassium_creatinine_monitoring":
    "checking potassium and creatinine", "ketone_monitoring": "ketone monitoring",
    "haemoglobin_monitoring": "haemoglobin monitoring", "iron_status_test": "iron status tests",
    "bone_mineral_test": "bone-mineral tests (calcium, phosphate, PTH, vitamin D)", "uACR_test": "a urine ACR test",
    "eGFR_creatinine": "creatinine-based eGFR", "eGFR_cystatin": "cystatin C-based eGFR",
    "measured_GFR": "measured GFR", "reagent_strip": "reagent strips (dipsticks)",
    "kidney_ultrasound": "a kidney ultrasound", "kidney_biopsy": "a kidney biopsy", "KFRE": "the KFRE risk equation",
    "nephrology_referral": "referral to nephrology", "diabetes_team": "referral to the diabetes team",
    "urology_referral": "referral to urology", "multidisciplinary_care": "multidisciplinary care",
    "KRT_preparation": "preparation for kidney replacement therapy", "sick_day_guidance": "sick-day guidance",
    "patient_education": "patient education", "other": "another action",
}
VERB_LABEL = {"start": "start / offer", "continue": "continue", "avoid": "avoid / do not use", "stop": "stop",
              "withhold": "temporarily withhold", "reduce_dose": "reduce the dose of", "do_not_modify": "do not change",
              "target": "aim for", "monitor": "monitor", "refer": "refer for", "test": "test with", "counsel": "advise on"}


def action_label(rv: RuleView) -> str:
    """'avoid dual_RAS_blockade' -> 'avoid / do not use: combining an ACE inhibitor with an ARB (dual RAS blockade)'.
    The plain-language target keeps the answer from confusing related interventions."""
    verb = VERB_LABEL.get(rv.verb, rv.verb.replace("_", " "))
    out = f"{verb}: {TARGET_LABEL.get(rv.target, rv.target.replace('_', ' '))}"
    return out + (f" ({rv.detail})" if rv.detail else "")


def fact_text(var: str, facts: dict) -> str:
    """The patient's value of `var` as text ('eGFR = 15 mL/min/1.73m²', 'pregnant = no')."""
    if var not in facts:
        return f"{var} not stated"
    v, unit = facts[var], (VARIABLES[var].unit or "")
    if isinstance(v, dict):
        sym = {"lt": "<", "le": "≤", "gt": ">", "ge": "≥", "eq": "="}[v["op"]]
        return f"{var} {sym} {v['value']:g} {unit}".strip()
    if isinstance(v, bool):
        return f"{var} = {'yes' if v else 'no'}"
    if isinstance(v, (int, float)):
        return f"{var} = {v:g} {unit}".strip()
    return f"{var} = {v}"


def not_applying(ev: Evaluation, limit: int = 6) -> list[tuple[RuleResult, list[tuple[dict, str]]]]:
    """Rules on the asked-about interventions that the patient's STATED facts rule out, with the failing
    condition(s) and the patient's value: [(result, [(condition, 'eGFR = 15 ...'), ...])].
    Rules ruled out only by an assumed default (e.g. child-only rules for an assumed adult) are left out:
    they say nothing about this patient."""
    if not ev.targets:
        return []
    out, seen = [], set()
    # a recommendation with several rules ("start if a) ... or b) ...") is not 'not applying' while
    # another of its rules for the same action still applies or may apply
    alive = {(r.rule.rec_id, r.rule.verb, r.rule.target) for r in ev.results.values() if r.status != EXCLUDED}
    for r in ev.by_status(EXCLUDED):
        key = (r.rule.rec_id, r.rule.verb, r.rule.target)
        if r.rule.target not in ev.targets or key in seen or key in alive:
            continue
        fails = []
        for c, ok in r.checks:
            if ok is not False:
                continue
            var = kg._canonical(c)[0]
            if var in ev.assumed_vars and c["var"] not in ev.user_facts and var not in ev.user_facts:
                continue
            fails.append((c, fact_text(var, ev.facts)))
        if not fails or len(fails) < sum(1 for _, ok in r.checks if ok is False):
            continue                                   # (also) ruled out by an assumption only
        seen.add(key)
        out.append((r, fails))
    # a rule whose other conditions hold is the most informative ("would apply, but eGFR is too low")
    out.sort(key=lambda x: -sum(1 for _, ok in x[0].checks if ok is True))
    return out[:limit]


def cite(rv: RuleView) -> str:
    rec = rv.rec
    grade = rec.get("grade_raw") or rec.get("year_tag") or ""
    return f"{SOURCE_LABEL[rv.source]} {rec['local_id']}{(' (' + grade + ')') if grade else ''}, p.{rec['page']}"


def trace(ev: Evaluation, show_excluded: bool = False) -> list[str]:
    mark = {True: "✓", False: "✗", None: "?"}
    lines = [f"Scope: {', '.join(SOURCE_LABEL[s] for s in sorted(ev.scope))}"]
    lines += [f"Assumed: {a}" for a in ev.assumptions]
    lines += [f"Input conflict: {c}" for c in ev.input_conflicts]
    for status in (APPLIES, POSSIBLE) + ((EXCLUDED,) if show_excluded else ()):
        for r in sorted(ev.by_status(status), key=lambda r: (r.rule.target, r.rule.source)):
            conds = " AND ".join(f"{_fmt_cond(c)} {mark[ok]}" for c, ok in r.checks) or "(everyone)"
            extra = (f"   missing: {', '.join(r.missing)}{'' if r.engaged else ' (dormant)'}") if r.missing else ""
            lines.append(f"[{status.upper():8s}] {r.rule.verb} {r.rule.target} — {cite(r.rule)}\n"
                         f"            IF {conds}{extra}")
    for c in ev.conflicts:
        state = "ACTIVE" if c["active"] else f"possible (depends on {', '.join(c['missing'])})"
        ra, rb = ev.results[c["a"]].rule, ev.results[c["b"]].rule
        lines.append(f"Conflict ({c['type']}, {state}): {ra.verb} {ra.target} [{cite(ra)}] vs "
                     f"{rb.verb} {rb.target} [{cite(rb)}]")
    for g in ev.gaps:
        lines.append(f"Coverage difference on {g['target']}: covered by {', '.join(SOURCE_LABEL[s] for s in g['covered_by'])}; "
                     f"no applicable rule in {', '.join(SOURCE_LABEL[s] for s in g['not_covered_by'])}")
    for v in ev.version_diffs:
        lines.append(f"Edition change: ADA 2025 {v['new'].split(':')[1]} ({v['grade_new']}) replaces "
                     f"ADA 2024 {v['old'].split(':')[1]} ({v['grade_old']})")
    return lines


# --------------------------------------------------------------------------- #
# Self-test with made-up scenarios (no benchmark data is used in src/engine)
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    graph = Graph()
    print(f"graph: {len(graph.rules)} rules, {len(graph.conflicts)} conflict edges\n")
    scenarios = [
        ("Protein intake, adult, eGFR 40", {"eGFR": 40.0, "age": 55}, {"dietary_protein"}),
        ("Starting ACEi/ARB with potassium 5.4", {"serum_potassium": 5.4, "age": 70}, {"ACEi_ARB"}),
        ("SGLT2i, eGFR 30, ACR 10 mg/mmol, diabetes unknown", {"eGFR": 30.0, "uACR": 10.0}, {"SGLT2i"}),
        ("UKKA only: starting SGLT2i on a sulfonylurea, HbA1c 50, eGFR 60",
         {"guideline": "UKKA_2023", "diabetes_type": "T2", "starting_sglt2i": True, "on_sulfonylurea": True,
          "hba1c": 50.0, "eGFR": 60.0}, {"sulfonylurea"}),
        ("Contradictory input", {"eGFR": 55.0, "ckd_g_category": "G4"}, {"SGLT2i"}),
    ]
    for title, facts, targets in scenarios:
        ev = evaluate(graph, facts, select_focus(graph, [], targets), targets=targets)
        print(f"=== {title}\nfacts: {facts}")
        print("\n".join(trace(ev)))
        print()
