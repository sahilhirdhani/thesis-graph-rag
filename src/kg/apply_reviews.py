"""
apply_reviews.py — merge human-reviewed rules into rules.json.

Takes the hand-checked rules in
    data/gold/rules_gold.json       (30 recs, also used to score the extraction pilot)
    data/gold/rules_reviewed.json   (further recs, checked against the recommendation text)
and writes them into data/processed/rules.json with status "reviewed", replacing what the
LLM extracted for those recs. extract_rules.py never overwrites a "reviewed" rec, so
re-running the extraction keeps these.

It also writes data/processed/review_todo.md: every rec whose rules still come from the
LLM, as readable IF-THEN lines next to the recommendation text, to review the rest.

Usage (from the project root, after extract_rules.py has finished):
    python src/kg/apply_reviews.py            # merge, then rebuild the graph: python src/kg/graph.py
    python src/kg/apply_reviews.py --force    # also replace recs you already edited and marked "reviewed"

Location: <project>/src/kg/apply_reviews.py
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_rules import validate  # type:ignore

PROC = ROOT / "data" / "processed"
GOLD = ROOT / "data" / "gold"
RULES = PROC / "rules.json"
SOURCES = [GOLD / "rules_gold.json", GOLD / "rules_reviewed.json"]


def fmt_rule(r: dict) -> str:
    sym = {"eq": "=", "ne": "≠", "lt": "<", "le": "≤", "gt": ">", "ge": "≥", "in": "in", "between": "between"}
    conds = " AND ".join(f"{c['var']} {sym[c['op']]} {c['value']}" for c in r["conditions"]) or "(everyone with CKD)"
    a = r["action"]
    return f"IF {conds} THEN {a['verb']} {a['target']}" + (f" — {a['detail']}" if a["detail"] else "")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true", help="replace recs already marked 'reviewed' in rules.json")
    args = ap.parse_args()

    recs = {json.loads(l)["id"]: json.loads(l) for l in (PROC / "recommendations.jsonl").read_text(encoding="utf-8").splitlines()}
    doc = json.loads(RULES.read_text(encoding="utf-8")) if RULES.exists() else {"recs": {}}
    added, kept, problems = 0, [], []
    for src in SOURCES:
        if not src.exists():
            continue
        for rid, v in json.loads(src.read_text(encoding="utf-8"))["recs"].items():
            if rid not in recs:
                problems.append(f"{src.name}: {rid} is not in recommendations.jsonl")
                continue
            rules, errors = validate(v["rules"])
            if errors:
                problems.append(f"{src.name}: {rid}: {errors}")
                continue
            cur = doc["recs"].get(rid, {})
            if cur.get("status") == "reviewed" and cur.get("rules") != rules and not args.force:
                kept.append(rid)
                continue
            doc["recs"][rid] = {"status": "reviewed", "rules": rules, "reviewed_from": src.name}
            added += 1
    RULES.write_text(json.dumps(doc, indent=1, ensure_ascii=False), encoding="utf-8")

    status: dict[str, int] = {}
    for v in doc["recs"].values():
        status[v["status"]] = status.get(v["status"], 0) + 1
    print(f"Merged {added} reviewed recs into {RULES.relative_to(ROOT)}  -> status {status}")
    if kept:
        print(f"Kept your own edits for {len(kept)} rec(s) (use --force to replace): {', '.join(kept)}")
    for p in problems:
        print("  problem:", p)

    todo = [(rid, v) for rid, v in doc["recs"].items() if v["status"] in ("llm", "failed")]
    lines = [f"# Recs still to review ({len(todo)})\n",
             "Correct the rules in rules.json and set the rec's status to \"reviewed\".\n"]
    for rid, v in sorted(todo, key=lambda x: (x[1]["status"] != "failed", x[0])):
        lines.append(f"\n## {rid}  [{v['status']}]\n> {recs[rid]['text']}\n")
        lines += [f"- {fmt_rule(r)}" for r in v["rules"]] or ["- (no rules)"]
    (PROC / "review_todo.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {(PROC / 'review_todo.md').relative_to(ROOT)}: {len(todo)} recs with LLM rules still to review. "
          f"Next: python src/kg/graph.py")


if __name__ == "__main__":
    main()