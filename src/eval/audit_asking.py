"""Read-only audit of B4 runs: unnecessary questions and facts invented from "don't know" replies.

    python src/eval/audit_asking.py --cases benchmark2

Changes nothing; prints a summary and writes results/<cases>/audit_asking.csv.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / "eval")]
from run_benchmark import CASE_FILES  # noqa: E402

DONT_KNOW = re.compile(r"\b(don'?t know|do not know|not known|unknown|no (further )?information|not available|can'?t say|unsure)\b", re.I)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", choices=list(CASE_FILES), default="benchmark2")
    args = ap.parse_args()
    cases = {c["case_id"]: c for c in json.loads(CASE_FILES[args.cases].read_text(encoding="utf-8"))["cases"]}
    rows = []
    for p in sorted((ROOT / "results" / args.cases / "ours").glob("*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        case = cases.get(r["case_id"], {})
        asked = [v for t in r.get("turns", []) for v in t.get("asked_vars", [])]
        invented = {}
        for ev in r.get("log", []):
            if ev.get("event") == "reply" and DONT_KNOW.search(ev.get("text", "")) and ev.get("facts"):
                invented.update(ev["facts"])
        rows.append({"run": p.stem, "case_id": r["case_id"], "needs_clarification": bool(case.get("requires_clarification")),
                     "branch": r.get("branch"), "n_questions": len(r.get("turns", [])), "asked": "; ".join(asked),
                     "invented_from_dont_know": json.dumps(invented) if invented else ""})
    if not rows:
        sys.exit("no B4 runs found")
    out = ROOT / "results" / args.cases / "audit_asking.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    u = [r for r in rows if r["branch"] == "unknown" or "__" not in r["run"]]   # one run per case
    no_need = [r for r in u if not r["needs_clarification"]]
    need = [r for r in u if r["needs_clarification"]]
    print(f"cases: {len(u)}  (needs clarification {len(need)}, does not {len(no_need)})")
    if no_need:
        asked = [r for r in no_need if r["n_questions"]]
        print(f"asked when NOT needed: {len(asked)}/{len(no_need)}")
        for r in asked:
            print(f"   {r['case_id']:12s} asked: {r['asked']}")
    if need:
        print(f"asked when needed:     {sum(1 for r in need if r['n_questions'])}/{len(need)}")
    bad = [r for r in rows if r["invented_from_dont_know"]]
    print(f"\nruns where a 'don't know' reply produced facts: {len(bad)}/{len(rows)}")
    for r in bad:
        print(f"   {r['run']:22s} {r['invented_from_dont_know']}")
    print(f"\nSaved {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()