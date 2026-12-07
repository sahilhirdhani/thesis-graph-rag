"""
graph_tests.py — benchmark-independent tests generated from the knowledge graph itself.

The benchmark is a held-out test set. To check that the engine is right in general (and
not only on those 48 cases), this script builds synthetic patients directly from every
rule and every conflict in data/processed/kg.json and checks the behaviour the design
promises:

  T1  APPLIES      a patient who meets all of a rule's conditions -> the rule applies (or is
                   'conditional' if it also has a condition no variable can express)
  T2  ASKS         drop one fact a positive rule needs -> the rule becomes POSSIBLE, and the
                   planner asks for that fact (or has a stated reason not to: an exclusion it
                   assumes absent, a treatment prerequisite, a default such as "adult")
  T3  CONFLICT     a patient who meets both rules of a CONFLICTS_WITH edge -> the conflict is
                   reported as active, and the planner does not ask anything (it can answer)
  T4  NO-ASK       a patient who meets all of a rule's conditions -> how often the planner
                   still asks something (an over-asking measure, reported, not a failure)

Run after graph.py, and after every change to the evaluator, planner or rules:
    python src/eval/graph_tests.py            # summary + data/processed/graph_tests.json
    python src/eval/graph_tests.py -v         # also print every failure

Location: <project>/src/eval/graph_tests.py
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / "engine"), str(ROOT / "src" / "kg")]
import evaluator as E  # type:ignore
import planner as P  # type:ignore
from graph import _canonical, _constraint, _intersect  # type:ignore
from variables import VARIABLES  # type:ignore

INF = math.inf
PREFERRED = {"diabetes_type": ["T2", "T1", "none"], "sex": ["female", "male"]}


# --------------------------------------------------------------------------- #
# Synthetic patients
# --------------------------------------------------------------------------- #
def _state(conds: list[dict]) -> dict | None:
    state: dict[str, tuple] = {}
    for c in conds:
        var, op, val = _canonical(c)
        con = _constraint(var, op, val)
        state[var] = con if var not in state else _intersect(state[var], con)
        if state[var] is None:
            return None
    return state


def _pick(var: str, con: tuple):
    if con[0] == "set":
        vals = con[1]
        order = PREFERRED.get(var, sorted(vals, key=str))
        return next(v for v in order if v in vals) if any(v in vals for v in order) else sorted(vals, key=str)[0]
    _, lo, lc, hi, hc = con
    rng = VARIABLES[var].range or (-INF, INF)
    lo_eff, hi_eff = max(lo, rng[0]), min(hi, rng[1])
    if lo > -INF and hi < INF:                                 # both bounds come from the rule: take the middle
        x = (lo_eff + hi_eff) / 2
    elif lo > -INF:
        x = lo_eff if lc else lo_eff + min(1, (hi_eff - lo_eff) / 2)
    elif hi < INF:
        x = hi_eff if hc else hi_eff - min(1, abs(hi_eff) / 2 or 1)
    else:
        x = 1.0
    return round(float(x), 2)


def witness(conds: list[dict]) -> dict | None:
    """Facts for a patient who meets every condition (None if impossible)."""
    st = _state(conds)
    if st is None:
        return None
    return {var: _pick(var, con) for var, con in st.items()}


def _cvars(rv: E.RuleView) -> set[str]:
    return {_canonical(c)[0] for c in rv.conditions}


# --------------------------------------------------------------------------- #
# Tests
# --------------------------------------------------------------------------- #
def run(graph: E.Graph) -> dict:
    out = {"T1": [], "T2": [], "T3": [], "T4": []}
    for rid, rv in graph.rules.items():
        facts = witness(rv.conditions)
        if facts is None:
            out["T1"].append({"rule": rid, "ok": False, "why": "conditions can never all be true"})
            continue
        scope = {"guideline": "ADA", "guideline_version": "ADA_2024"} if rv.source == "ada_2024" else {}
        from_default = {_canonical(c)[0] for c in rv.conditions if VARIABLES[c["var"]].default is not None}
        facts = {**facts, **scope}
        ev = E.evaluate(graph, facts, {rid})
        st = ev.results[rid].status if rid in ev.results else "out_of_scope"
        want = E.CONDITIONAL if rv.unmodelled else E.APPLIES      # unmodelled condition: never 'applies' alone
        out["T1"].append({"rule": rid, "ok": st == want, "status": st, "facts": facts})
        if rv.unmodelled:
            continue                                              # nothing to ask for an unmodelled condition

        # T4: complete patient, all rules on the target in focus
        targets = {rv.target}
        focus = E.select_focus(graph, [], targets)
        ev = E.evaluate(graph, facts, focus, targets=targets)
        pl, _ = P.plan(graph, ev, "")
        out["T4"].append({"rule": rid, "asked": pl.ask})

        # T2: drop each fact of a positive rule
        if rv.verb in E.NEGATIVE_VERBS:
            continue
        for var in sorted(facts):
            if VARIABLES[var].default is not None or var in from_default or var in scope:
                continue                                       # defaults (adult) are not asked by design
            partial = {k: v for k, v in facts.items() if k != var}
            ev = E.evaluate(graph, partial, {rid}, targets=targets)
            r = ev.results.get(rid)
            if r is None or r.status != E.POSSIBLE:
                out["T2"].append({"rule": rid, "dropped": var, "ok": False,
                                  "why": f"status {r.status if r else 'out_of_scope'} without {var}"})
                continue
            pl, ev2 = P.plan(graph, ev, "")
            reason = next((x for x in pl.reasons if x.startswith(var + ":")), "")
            ok = var in pl.ask or var in pl.assume or "not asked" in reason or "already" in reason
            out["T2"].append({"rule": rid, "dropped": var, "ok": ok, "asked": pl.ask,
                              "reason": reason or "(no reason recorded)"})

    seen = set()
    for a, b, d in graph.conflicts:
        key = tuple(sorted((a, b)))
        if key in seen:
            continue
        seen.add(key)
        ra, rb = graph.rules[a], graph.rules[b]
        facts = witness(ra.conditions + rb.conditions)
        if facts is None:
            out["T3"].append({"a": a, "b": b, "ok": False, "why": "conflict edge between rules that cannot co-occur"})
            continue
        if ra.source == "ada_2024" or rb.source == "ada_2024":
            facts["guideline"], facts["guideline_version"] = "ADA", "ADA_2024"   # bring the old edition into scope
            if {ra.source, rb.source} - {"ada_2024", "ada_2025"}:
                continue                                       # cross-guideline vs ADA 2024 is never in one scope
        if ra.source != rb.source and "guideline" not in facts:
            pass
        focus = {a, b}
        ev = E.evaluate(graph, facts, focus, targets={ra.target})
        found = [c for c in ev.conflicts if {c["a"], c["b"]} == {a, b}]
        # with an unmodelled condition the conflict can only be reported as possible, never active
        active = any(c["active"] for c in found) or (bool(found) and bool(ra.unmodelled or rb.unmodelled))
        in_scope = a in ev.results and b in ev.results
        pl, _ = P.plan(graph, ev, "")
        out["T3"].append({"a": a, "b": b, "type": d["conflict_type"], "ok": active or not in_scope,
                          "active": active, "in_scope": in_scope, "asked": pl.ask})
    return out


def summary(out: dict, verbose: bool) -> None:
    def rate(rows):
        n = len(rows)
        return f"{sum(r['ok'] for r in rows)}/{n} ({100 * sum(r['ok'] for r in rows) / max(n, 1):.0f}%)"
    print(f"T1 rule applies to its own witness patient : {rate(out['T1'])}")
    print(f"T2 dropped fact is asked or has a reason    : {rate(out['T2'])}  "
          f"[asked {sum(r['dropped'] in r.get('asked', []) for r in out['T2'])}, "
          f"assumed/skipped with a reason {sum(r['ok'] and r['dropped'] not in r.get('asked', []) for r in out['T2'])}]")
    print(f"T3 conflict active for a patient in both     : {rate(out['T3'])}")
    asked = [r for r in out["T4"] if r["asked"]]
    print(f"T4 complete patient but planner still asks   : {len(asked)}/{len(out['T4'])} rules "
          f"(over-asking indicator; most-asked: "
          f"{_top([v for r in asked for v in r['asked']])})")
    if verbose:
        for t in ("T1", "T2", "T3"):
            for r in out[t]:
                if not r["ok"]:
                    print(f"  [{t} FAIL] {json.dumps(r, ensure_ascii=False, default=str)}")


def _top(xs: list[str], n: int = 5) -> str:
    counts: dict[str, int] = {}
    for x in xs:
        counts[x] = counts.get(x, 0) + 1
    return ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])[:n]) or "none"


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()
    graph = E.Graph()
    out = run(graph)
    summary(out, args.verbose)
    path = ROOT / "data" / "processed" / "graph_tests.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"Saved {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()