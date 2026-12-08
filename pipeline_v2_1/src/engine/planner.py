"""
planner.py — File 8 of the CKD GraphRAG pipeline (no LLM).

Decides, from an Evaluation (evaluator.py), whether to ASK the user something or
ANSWER now — and if asking, which facts (at most MAX_ASK, bundled into one question).

Policy (in priority order)
  0. Contradictory input ("CKD G4" with eGFR 50)            -> ask which is right.
  1. Safety facts (variables.py safety=True) that decide an engaged conflict -> always ask.
  2. Context: "ADA" named without a year and the editions differ for this case -> ask the edition.
  3. Facts that change the outcome of ENGAGED rules (positive requirements)  -> ask.
     "Changes the outcome" = trying each possible value changes which guideline
     recommends which action (and value, for targets/doses) — see decisive().
  4. Exclusions ("not a transplant", "not ADPKD") in engaged rules -> do NOT ask; assume
     absent and state it — unless the query hints at them (mentions them, or eGFR < 20
     makes dialysis/transplant plausible), then treat as 3.
  3b. If the asked treatment has only one or two "exceptions" left open (a rule on it whose only
     unknown condition is that fact: "avoid low-protein diets if metabolically unstable"), they are
     asked instead of assumed absent; with more, they stay assumptions/caveats (see exception_facts).
  5. Facts that only appear in DORMANT rules (nothing about them stated) -> not asked;
     their negative actions become caveats ("stop SGLT2i if DKA develops").
  6. Jurisdiction (UK / US / international): asked only on the first turn, when no patient
     fact is left to ask and guidelines in scope still disagree for this case. After the user
     has answered something, the answer presents each guideline's position instead.
  If a level-0/1 question is needed, only those are asked in this turn (their answer may
  settle everything else); the rest can follow in the next turn.
  Nothing passes -> answer.

Location: <project>/src/engine/planner.py
Self-test: python src/engine/planner.py     (needs data/processed/kg.json)
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evaluator as E  # noqa: E402
from evaluator import EXCLUDED, POSSIBLE  # noqa: E402

VARIABLES = E.VARIABLES
MAX_ASK = 3
NEGATIVE_VERBS = {"avoid", "stop", "withhold", "reduce_dose"}
VALUE_VERBS = {"target", "monitor", "reduce_dose"}           # actions whose value matters, not just the action
# Ask a fact only if it changes WHAT TO DO (the set of actions/values across the guidelines in scope),
# not merely WHICH guideline recommends it: "ADA already recommends referral; KDIGO would too if
# KFRE >= 3%" is stated in the answer, not asked. Set False for the earlier per-guideline behaviour.
ACTION_LEVEL = True
JURISDICTION_OF = {"nice_ng203": "UK", "ukka_2023": "UK", "ada_2025": "US", "ada_2024": "US", "kdigo_2024": "international"}


@dataclass
class Plan:
    action: str                                       # "ask" | "answer"
    ask: list[str] = field(default_factory=list)      # variables to ask about, highest priority first
    assume: dict[str, Any] = field(default_factory=dict)   # exclusion facts assumed absent
    assumptions: list[str] = field(default_factory=list)   # readable, for the answer
    caveats: list[str] = field(default_factory=list)       # dormant exceptions, for the answer
    reasons: list[str] = field(default_factory=list)       # why each fact was / was not asked


# --------------------------------------------------------------------------- #
# Does knowing a variable change the outcome?
# --------------------------------------------------------------------------- #
def _test_values(var: str, ev: E.Evaluation, rules: list[E.RuleResult]) -> list[Any]:
    """Representative values of `var` consistent with what is already known."""
    v = VARIABLES[var]
    known = E._fact_constraint(var, ev.facts)
    if v.type == "bool":
        vals: list[Any] = [True, False]
    elif v.type == "category":
        vals = list(v.values)
    else:
        cuts = set()
        for r in rules:
            for c in r.rule.conditions:
                cv, op, val = E.kg._canonical(c)
                if cv != var:
                    continue
                con = E.kg._constraint(cv, op, val)
                if con[0] == "interval":
                    cuts |= {x for x in (con[1], con[3]) if abs(x) != E.INF}
        vals = []
        for t in sorted(cuts):
            eps = max(abs(t) * 0.01, 0.01)
            vals += [t - eps, t, t + eps]
        vals = vals or [0.0]
    if known is None:
        return vals
    if known[0] == "set":
        return [x for x in vals if x in known[1]]
    _, lo, lc, hi, hc = known
    return [x for x in vals if (x > lo or (lc and x == lo)) and (x < hi or (hc and x == hi))]


def _covered(rules: list[E.RuleResult], facts: dict, assumed: frozenset, by_source: bool = not ACTION_LEVEL) -> frozenset:
    """What each guideline still recommends under these facts: (guideline, action,
    intervention[, value]) for every rule that applies, or is possible and engaged.
    The value (detail) is included only for actions that carry one (targets, monitoring,
    dose changes), so e.g. NICE BP <140 vs <130 differ, but a grade upgrade within a
    guideline that already recommends the action does not count."""
    out = set()
    for r in rules:
        checks = [(c, E.eval_condition(c, facts)[0]) for c in r.rule.conditions]
        if any(ok is False for _, ok in checks):
            continue
        applies = all(ok is True for _, ok in checks)
        engaged = not checks or any(ok is True and c["var"] not in assumed for c, ok in checks)
        if applies or engaged:
            out.add((r.rule.source if by_source else "", r.rule.verb, r.rule.target,
                     r.rule.detail if r.rule.verb in VALUE_VERBS else ""))
    return frozenset(out)


def _uses(r: E.RuleResult, var: str) -> bool:
    return any(c["var"] == var or E.kg._canonical(c)[0] == var for c in r.rule.conditions)


def _falsify(var: str, r: E.RuleResult, ev: E.Evaluation):
    """A value of `var` that makes rule r's condition on it false (None if there is none)."""
    for x in _test_values(var, ev, [r]):
        if any((c["var"] == var or E.kg._canonical(c)[0] == var) and E.eval_condition(c, {**ev.facts, var: x})[0] is False
               for c in r.rule.conditions):
            return x
    return None


def or_groups(ev: E.Evaluation) -> list[set[str]]:
    """Facts that are interchangeable alternatives inside one recommendation: two of its
    live rules are identical except that each has one different unknown condition
    (e.g. NICE finerenone: 'on an SGLT2i' OR 'SGLT2i unsuitable')."""
    by_rec: dict[str, list[E.RuleResult]] = {}
    for r in ev.results.values():
        if r.status != EXCLUDED:
            by_rec.setdefault(r.rule.rec_id, []).append(r)
    groups: list[set[str]] = []
    for rules in by_rec.values():
        for i, r1 in enumerate(rules):
            for r2 in rules[i + 1:]:
                k1 = {E.kg.json.dumps(c, sort_keys=True) for c in r1.rule.conditions}
                k2 = {E.kg.json.dumps(c, sort_keys=True) for c in r2.rule.conditions}
                only1, only2 = k1 - k2, k2 - k1
                if len(only1) == len(only2) == 1:
                    c1, c2 = E.kg.json.loads(next(iter(only1))), E.kg.json.loads(next(iter(only2)))
                    v1, v2 = E.kg._canonical(c1)[0], E.kg._canonical(c2)[0]
                    if v1 != v2 and v1 in r1.missing and v2 in r2.missing:
                        for g in groups:
                            if g & {v1, v2}:
                                g |= {v1, v2}
                                break
                        else:
                            groups.append({v1, v2})
    return groups


def decisive(var: str, ev: E.Evaluation, groups: list[set[str]] | None = None) -> bool:
    """True if different values of `var` change what the guidelines recommend.
    Members of an OR-group are also tested with the other alternatives ruled out."""
    # safety facts (potassium, pregnancy, ...) keep the per-guideline test: a restriction from ANY
    # guideline matters even if another guideline does not mention it
    by_source = not ACTION_LEVEL or VARIABLES[var].safety
    if VARIABLES[var].safety and ev.targets:
        # a safety fact that is a precondition of a recommendation on the asked-about intervention
        # (e.g. K+ <= 5.0 before starting finerenone) is worth asking even if another guideline omits it
        for r in ev.results.values():
            if r.status == POSSIBLE and var in r.missing and r.rule.target in ev.targets and r.engaged \
                    and r.rule.verb in E.POSITIVE_VERBS and r.polarity(var) == "positive" \
                    and _falsify(var, r, ev) is not None:
                return True
    key = (lambda r: (r.rule.source, r.rule.verb, r.rule.target)) if by_source else \
          (lambda r: (r.rule.verb, r.rule.target))
    keys = {key(r) for r in ev.results.values() if r.status not in (EXCLUDED, E.CONDITIONAL) and _uses(r, var)}
    # every live rule giving the same action/intervention (from any guideline in scope), so that
    # another recommendation already covering it is taken into account
    rules = [r for r in ev.results.values() if r.status not in (EXCLUDED, E.CONDITIONAL) and key(r) in keys]
    if not rules:
        return False
    assumed = ev.assumed_vars
    vals = _test_values(var, ev, rules)
    if len({_covered(rules, {**ev.facts, var: x}, assumed, by_source) for x in vals}) > 1:
        return True
    for g in groups or []:
        if var not in g:
            continue
        base = dict(ev.facts)
        for other in g - {var}:
            r = next((r for r in rules if _uses(r, other)), None)
            fx = _falsify(other, r, ev) if r else None
            if fx is not None:
                base[other] = fx
        if len({_covered(rules, {**base, var: x}, assumed, by_source) for x in vals}) > 1:
            return True
    return False


# --------------------------------------------------------------------------- #
# Hints in the query
# --------------------------------------------------------------------------- #
def hinted(var: str, ev: E.Evaluation, query: str) -> bool:
    q = query.lower()
    v = VARIABLES[var]
    words = [var.replace("_", " ")] + [s.lower() for s in v.synonyms]
    if any(re.search(r"\b" + re.escape(w) + r"\b", q) for w in words if len(w) > 2):
        return True
    if var in ("dialysis", "kidney_transplant"):
        e = E.bounds(ev.facts["eGFR"])[1] if "eGFR" in ev.facts else None
        return (e is not None and e < 20) or ev.facts.get("ckd_g_category") == "G5"
    return False


PREGNANCY_VARS = {"pregnant", "planning_pregnancy", "breastfeeding"}


def plausible(var: str, ev: E.Evaluation) -> bool:
    """Safety facts that are realistic for this patient even though nothing was said about them."""
    f = ev.facts
    if var in PREGNANCY_VARS:
        if f.get("sex") != "female" or f.get("childbearing_potential") is False:
            return False
        if f.get("childbearing_potential") is True:
            return True
        if f.get("age") is None:
            return False
        lo, hi = E.bounds(f["age"])
        return lo <= 50 and hi >= 15
    return False


def _conflict_triggers(ev: E.Evaluation) -> set[str]:
    """Unknown facts that would TRIGGER one side of an engaged conflict (e.g. pregnant = true for
    'stop SGLT2i if pregnant'). Facts that are only an exclusion of a rule (transplant = false)
    are not triggers: those are assumed absent unless hinted."""
    out = set()
    for c in ev.conflicts:
        ra, rb = ev.results[c["a"]], ev.results[c["b"]]
        if not (ra.engaged and rb.engaged):
            continue
        for r in (ra, rb):
            out |= {v for v in r.missing if r.polarity(v) == "positive"}
    return out


def _dialysis_implausible(ev: E.Evaluation) -> bool:
    e = E.bounds(ev.facts["eGFR"])[0] if "eGFR" in ev.facts else None
    return (e is not None and e >= 20) or ev.facts.get("ckd_g_category") in ("G1", "G2", "G3a", "G3b", "G4")


# --------------------------------------------------------------------------- #
# Planning
# --------------------------------------------------------------------------- #
def _cite(rr: E.RuleResult) -> str:
    return E.cite(rr.rule)


def _assume_value(var: str, cond_value: Any, op: str) -> Any:
    """The value that satisfies an exclusion condition (X = false -> false; X != v -> 'other')."""
    v = VARIABLES[var]
    if v.type == "bool":
        return cond_value
    others = [x for x in v.values if x != cond_value and x != "unknown"]
    return "other" if "other" in others else others[0]


MAX_EXCEPTIONS_TO_ASK = 2


def exception_facts(ev: E.Evaluation) -> dict[str, list[E.RuleResult]]:
    """Facts that are the ONE thing standing between the patient and an exception on the asked
    treatment: a rule on an asked intervention that says not to give it / to stop / to change it
    (negative verb), or a positive rule on it, whose only unknown condition is this fact.
    ("Avoid low-protein diets if metabolically unstable", "continue the ACE inhibitor unless volume
    depleted".) Rules that need a treatment situation nobody mentioned (on_X unknown) are left out."""
    out: dict[str, list[E.RuleResult]] = {}
    if not ev.targets:
        return out
    for r in ev.by_status(POSSIBLE):
        if r.rule.target not in ev.targets:
            continue
        unknown = {E.kg._canonical(c)[0] for c, ok in r.checks if ok is None}
        if len(unknown) != 1:
            continue
        var = next(iter(unknown))
        if var not in VARIABLES or VARIABLES[var].group in ("medication", "context"):
            continue
        if var in ("dialysis", "kidney_transplant") and _dialysis_implausible(ev):
            continue                                   # eGFR 20+: not a dialysis question
        if r.rule.verb not in NEGATIVE_VERBS and not r.engaged:
            continue
        out.setdefault(var, []).append(r)
    return out


def _few_exceptions(ev: E.Evaluation) -> set[str]:
    """When an asked treatment has only one or two such exceptions, asking about them is a short,
    specific question and settles the answer; with more, asking would turn into a questionnaire, so
    they stay assumptions / caveats as before."""
    ex = exception_facts(ev)
    return set(ex) if 0 < len(ex) <= MAX_EXCEPTIONS_TO_ASK else set()


def _exclusions(ev: E.Evaluation, query: str, asked_before: set[str], use_few: bool = True) -> tuple[dict, list[str]]:
    """Pass 1: exclusions in engaged rules that nobody mentioned -> assume absent
    (unless safety-critical in an engaged conflict, hinted in the query, or one of the few
    exceptions on the asked treatment)."""
    conflict_vars = _conflict_triggers(ev)
    few = _few_exceptions(ev) if use_few else set()
    assume, notes = {}, []
    for var, uses in ev.missing_detail().items():
        if var in few and var not in asked_before:
            continue
        engaged = [u for u in uses if u["engaged"]]
        if var == "dialysis" and var not in asked_before and not hinted(var, ev, query) and _dialysis_implausible(ev):
            assume[var] = False                   # an eGFR of 20+ (or G1-G4) is not a dialysis patient
            notes.append(f"dialysis = False (assumed: eGFR {ev.facts.get('eGFR', ev.facts.get('ckd_g_category'))} "
                         f"and dialysis not mentioned)")
            continue
        if not engaged or var in asked_before or not all(u["polarity"] == "negative" for u in engaged):
            continue
        if (VARIABLES[var].safety and (var in conflict_vars or plausible(var, ev))) or hinted(var, ev, query):
            continue                       # safety exclusion that matters or is realistic here: ask, don't assume
        rr = ev.results[engaged[0]["rule"]]
        cond = next(c for c, ok in rr.checks if ok is None and (c["var"] == var or E.kg._canonical(c)[0] == var))
        assume[var] = _assume_value(var, cond["value"], cond["op"])
        notes.append(f"{var} = {assume[var]} (assumed: exclusion in {_cite(rr)} not mentioned)")
    return assume, notes


def plan(graph: E.Graph, ev: E.Evaluation, query: str = "", asked_before: set[str] | None = None,
         max_ask: int = MAX_ASK, can_ask: bool = True) -> tuple[Plan, E.Evaluation]:
    """Return (plan, evaluation with the plan's assumptions applied).
    can_ask=False (no-ask system, lookups, or no more questions allowed): the few-exceptions rule
    (3b) is off, so what is assumed and stated is exactly as if asking did not exist — the asking
    policy only changes what is ASKED, never the answer given without asking."""
    asked_before = asked_before or set()
    assume, notes = _exclusions(ev, query, asked_before, use_few=can_ask)
    if assume:                                               # pass 2: judge with exclusions assumed
        ev = E.evaluate(graph, ev.user_facts, ev.focus, assume=assume, assume_notes=notes, targets=set(ev.targets))
    p = Plan("answer", assume=assume)
    p.assumptions += ev.assumptions
    p.reasons += [f"{v}: exclusion, not mentioned -> assumed absent" for v in assume]
    candidates: list[tuple[int, int, str, str]] = []          # (priority, -weight, var, why)

    # 0. contradictions in what the user said
    for msg in ev.input_conflicts:
        var = msg.split(":")[0]
        if var in VARIABLES and var not in asked_before:
            candidates.append((0, 0, var, f"contradiction: {msg}"))

    conflict_vars = _conflict_triggers(ev)
    groups = or_groups(ev)
    few = (_few_exceptions(ev) - set(asked_before) - set(ev.facts)) if can_ask else set()
    for var, uses in ev.missing_detail().items():
        if var in asked_before:
            p.reasons.append(f"{var}: already asked, user could not say -> left unknown")
            continue
        if var in few:
            candidates.append((3, -len(uses) - 1, var, "the only open exception on the asked treatment"))
            continue
        engaged = [u for u in uses if u["engaged"]]
        if not engaged and VARIABLES[var].safety and plausible(var, ev):
            candidates.append((1, -1 if var == "pregnant" else 0, var,
                               "safety fact, plausible for this patient (e.g. woman of childbearing age)"))
            continue
        if not engaged:                                       # dormant only: negative ones become caveats below
            p.reasons.append(f"{var}: not asked — only needed by rules about a situation nobody mentioned (dormant)")
            continue
        if VARIABLES[var].group == "medication" and all(u["polarity"] == "positive" for u in engaged) \
                and not any(VARIABLES[v].group == "medication" for v in ev.user_facts if v in VARIABLES):
            p.reasons.append(f"{var}: not asked — treatment prerequisite and no current treatment was mentioned; "
                             f"the answer states it as a condition")
            continue
        if not decisive(var, ev, groups):
            p.reasons.append(f"{var}: not asked — no value of it changes which guidelines recommend what")
        elif VARIABLES[var].safety and var in conflict_vars:
            candidates.append((1, -len(engaged), var, "safety fact that decides an engaged conflict"))
        elif VARIABLES[var].safety and plausible(var, ev):
            candidates.append((1, -len(engaged) - (1 if var == "pregnant" else 0), var,
                               "safety exclusion, plausible for this patient (e.g. woman of childbearing age)"))
        else:
            candidates.append((3, -len(engaged), var, "changes which guidelines recommend what"))

    # 2. ADA edition
    if ev.version_diffs and "guideline_version" not in ev.facts and "guideline_version" not in asked_before:
        candidates.append((2, 0, "guideline_version",
                           f"ADA named without a year; editions differ ({len(ev.version_diffs)} changed recommendation(s))"))

    # 2b. an ACTIVE disagreement between guidelines of different jurisdictions: no patient fact can
    #     resolve it, so which guideline applies is the first thing to ask (first turn only)
    if not asked_before and "jurisdiction" not in ev.facts and "guideline" not in ev.facts:
        live = set()
        for c in ev.conflicts:
            ra, rb = ev.results[c["a"]], ev.results[c["b"]]
            if c.get("kind") == "disagreement" and c["active"] and (not ev.targets or c["target"] in ev.targets) \
                    and JURISDICTION_OF[ra.rule.source] != JURISDICTION_OF[rb.rule.source]:
                live |= {JURISDICTION_OF[ra.rule.source], JURISDICTION_OF[rb.rule.source]}
        if len(live) > 1:
            candidates.append((2, 0, "jurisdiction", f"guidelines from {sorted(live)} disagree and no patient "
                                                     f"fact resolves it"))

    # 6. jurisdiction: first turn only, and only if nothing about the patient is left to ask.
    #    Later in a dialogue the answer presents each guideline's position instead.
    if not asked_before and not any(pr in (0, 1, 3) or v == "jurisdiction" for pr, _, v, _ in candidates) \
            and "jurisdiction" not in ev.facts and "guideline" not in ev.facts:
        disagree = set()
        for c in ev.conflicts:
            ra, rb = ev.results[c["a"]], ev.results[c["b"]]
            if ra.engaged and rb.engaged and JURISDICTION_OF[ra.rule.source] != JURISDICTION_OF[rb.rule.source]:
                disagree |= {JURISDICTION_OF[ra.rule.source], JURISDICTION_OF[rb.rule.source]}
        for g in ev.gaps:
            if {JURISDICTION_OF[s] for s in g["covered_by"]} != {JURISDICTION_OF[s] for s in g["not_covered_by"]}:
                disagree |= {JURISDICTION_OF[s] for s in g["covered_by"] + g["not_covered_by"]}
        if len(disagree) > 1:
            candidates.append((6, 0, "jurisdiction", f"guidelines from {sorted(disagree)} disagree for this case"))

    # 5. caveats from dormant negative rules
    seen = set()
    for r in ev.by_status(POSSIBLE):
        if r.engaged or r.rule.verb not in NEGATIVE_VERBS or (r.rule.rec_id, r.rule.verb) in seen:
            continue
        seen.add((r.rule.rec_id, r.rule.verb))
        conds = " and ".join(E._fmt_cond(c) for c, ok in r.checks if ok is not True)
        p.caveats.append(f"{E.action_label(r.rule)} if {conds} — {_cite(r)}")

    candidates.sort()
    if any(pr <= 1 for pr, *_ in candidates):                 # safety / contradictions first, on their own:
        candidates = [c for c in candidates if c[0] <= 1]      # their answer may make the rest unnecessary
    chosen: list[str] = []
    for _, _, var, why in candidates:
        if var not in chosen:
            chosen.append(var)
            p.reasons.append(f"{var}: ASK — {why}")
        if len(chosen) == max_ask:
            break
    if chosen:
        p.action, p.ask = "ask", chosen
    return p, ev


# --------------------------------------------------------------------------- #
# Self-test with made-up scenarios (NOT benchmark cases: no benchmark data is used
# anywhere in src/engine). Facts and interventions are typed in by hand here; in the
# pipeline they come from the query via answer.py.
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    graph = E.Graph()
    scenarios = [
        ("SGLT2i, eGFR 40, diabetes status unknown", {"eGFR": 40.0, "uACR": 8.0}, {"SGLT2i"}),
        ("SGLT2i, T2D, eGFR 40 (nothing missing)", {"eGFR": 40.0, "uACR": 8.0, "diabetes_type": "T2"}, {"SGLT2i"}),
        ("finerenone, T2D, eGFR 30, ACR 20, max ACEi", {"diabetes_type": "T2", "eGFR": 30.0, "uACR": 20.0,
                                                        "on_rasi": True, "rasi_max_tolerated": True}, {"ns_MRA"}),
        ("ACEi in a 30-year-old woman with diabetes and hypertension",
         {"sex": "female", "age": 30, "childbearing_potential": True, "has_diabetes": True, "hypertension": True}, {"ACEi_ARB"}),
        ("BP target, adult with hypertension, ACR unknown", {"age": 60, "hypertension": True}, {"BP_target"}),
        ("contradictory input", {"eGFR": 55.0, "ckd_g_category": "G4"}, {"SGLT2i"}),
    ]
    for title, facts, targets in scenarios:
        ev = E.evaluate(graph, facts, E.select_focus(graph, [], targets), targets=targets)
        pl, ev = plan(graph, ev, "")
        print(f"\n=== {title}\n  facts: {facts}\n  plan: {pl.action.upper()} {pl.ask}")
        for r in pl.reasons:
            print(f"    {r}")
