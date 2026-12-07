"""
oracle_planner.py — DIAGNOSTIC ONLY (src/eval), not part of the system.

Runs the planner on benchmark cases with ORACLE inputs: the case's `patient_known`
(converted by factor_map.gold_facts) as the facts, and the interventions the case is
about given by hand. This bypasses the LLM fact extractor and retrieval, so it measures
the planner's logic alone: "which questions would it ask if extraction were perfect?"

Report it separately as an upper bound for the planner. It must never be mixed with
system results: the real system receives only each case's `query` (src/engine/app.py).

Usage: python src/eval/oracle_planner.py        (needs data/processed/kg.json)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src" / "engine"))
sys.path.insert(0, str(ROOT / "src" / "eval"))
import evaluator as E  # type:ignore
import planner as P  # type:ignore
from factor_map import gold_facts, score_factors  # type:ignore

# Interventions each case is about (oracle). In the system these come from the query.
ORACLE_TARGETS = {
    "CONF_01": {"dietary_protein"}, "CONF_02": {"BP_target"}, "CONF_03": {"SGLT2i"}, "CONF_04": {"SGLT2i"},
    "CONF_05": {"ns_MRA"}, "CONF_06": {"SGLT2i"}, "CONF_11": {"SGLT2i"}, "CONF_13": {"ACEi_ARB"},
    "CONF_16": {"ACEi_ARB"}, "CONF_20": {"SGLT2i"}, "CONF_21": {"ACEi_ARB"},
}

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    graph = E.Graph()
    cases = {c["case_id"]: c for c in json.loads((ROOT / "data" / "benchmark_48.json").read_text(encoding="utf-8"))["cases"]}
    rec = prec = n = 0
    for cid, targets in ORACLE_TARGETS.items():
        case = cases[cid]
        ev = E.evaluate(graph, gold_facts(case), E.select_focus(graph, [], targets), targets=targets)
        pl, ev = P.plan(graph, ev, case["query"])
        sc = score_factors(case, set(pl.ask))
        rec += sc["recall"]
        prec += sc["precision"]
        n += 1
        print(f"{cid}: asks {pl.ask or '(nothing)'}  expected {case['missing_factors']}  "
              f"recall {sc['recall']:.2f} precision {sc['precision']:.2f}")
    print(f"\nORACLE planner (perfect facts): mean recall {rec/n:.2f}, mean precision {prec/n:.2f} over {n} cases")