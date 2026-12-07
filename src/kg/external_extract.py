"""
external_extract.py — rule extraction with an external chat model (e.g. Gemini in the browser).

Same task, same instructions, same variables/verbs/targets and the same checks as
extract_rules.py — only the model runs outside this project. Two steps:

1. EXPORT: write self-contained prompt files, ~25 recommendations each.
       python src/kg/external_extract.py export --pilot          # the 30 gold recs (to score the model first)
       python src/kg/external_extract.py export                  # every rec without hand-checked rules
       python src/kg/external_extract.py export --ids-file data/external/retry_ids.txt   # re-send failures
   -> data/external/<run>/prompts/batch_01.txt, batch_02.txt, ... and manifest.json

   Paste each batch file into the chat as one message (a new chat every few batches keeps
   answers complete). Save the model's whole reply as a .txt file in
   data/external/<run>/replies/ with the SAME name as the prompt (batch_01.txt, ...). Files are
   read in name order, so a re-sent batch (higher number) replaces the earlier answer.

2. IMPORT: parse, validate and merge the replies.
       python src/kg/external_extract.py import --pilot --model "gemini-2.5-pro"
       python src/kg/external_extract.py import --model "gemini-2.5-pro"
   * every rule goes through extract_rules.validate() (variables, operators, unit conversion in
     code, impossible condition sets, duplicates) and the text checks (diabetes polarity);
   * a rec that fails is stored with status "failed" and its errors, and listed in retry_ids.txt;
   * full run: merged into data/processed/rules.json with status "llm" and the model name;
     recs with status "reviewed" or "gold" are never touched;
   * pilot: scored against data/gold/rules_gold.json exactly like the Qwen pilot, saved as
     data/processed/rules_pilot_<model>.json.
   Conditions the model could not express with our variables are kept ("unmodelled") and
   collected in data/external/<run>/unmodelled.md — the input for extending variables.py
   from the guidelines themselves.

For the thesis: record the model name/version shown in the chat and the dates; keep the
prompt and reply files (they are the extraction log).

Location: <project>/src/kg/external_extract.py
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import extract_rules as X  # type:ignore

EXT = ROOT / "data" / "external"
REVIEWED = ROOT / "data" / "gold" / "rules_reviewed.json"

INSTRUCTIONS = """You will convert clinical guideline recommendations about chronic kidney disease (CKD) into IF-THEN rules.
Follow the rules below exactly — the output is parsed by a program.

{system}
UNMODELLED CONDITIONS
- If the text has a condition that none of the variables can express (e.g. "diabetes duration ≥5 years",
  "on lithium"), do NOT invent a variable. Put it in the rule's "unmodelled" list as short text, and keep the
  rule with the conditions that can be expressed.

EXAMPLES (input -> rules)
{examples}

OUTPUT FORMAT
Return ONE JSON object in a single ```json code block, nothing else, with an entry for EVERY recommendation id
below (use {{"rules": []}} when there is no patient action):
```json
{{"batch": "{batch}", "results": {{
  "<recommendation id>": {{"rules": [{{"conditions": [{{"var": "...", "op": "...", "value": ..., "unit": "..."}}],
                                     "action": {{"verb": "...", "target": "...", "detail": "..."}},
                                     "unmodelled": []}}]}}
}}}}
```

RECOMMENDATIONS ({n})
{recs}
"""


def _instructions(batch: str, items: list[dict]) -> str:
    system = X.SYSTEM_PROMPT.format(verbs=", ".join(X.VERBS), targets=", ".join(X.TARGETS),
                                    catalogue=X.variable_catalogue())
    system = system.replace('Output JSON: {"rules": [ {"conditions": [...], "action": {...}} ]}\n', "")
    examples = "\n\n".join(f"{q}\n-> {json.dumps(a, ensure_ascii=False)}" for q, a in X.FEW_SHOT)
    recs = "\n\n".join(f"### id: {r['id']}\n{X.user_message(r)}" for r in items)
    return INSTRUCTIONS.format(system=system, examples=examples, batch=batch, n=len(items), recs=recs)


def _recs() -> dict[str, dict]:
    return {json.loads(l)["id"]: json.loads(l)
            for l in (X.PILOT_DIR / "recommendations.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}


def _hand_checked() -> set[str]:
    ids = set(X.load_json(X.GOLD_FILE, {"recs": {}})["recs"])
    ids |= set(X.load_json(REVIEWED, {"recs": {}})["recs"])
    ids |= {r for r, v in X.load_json(X.OUT_FILE, {"recs": {}})["recs"].items() if v.get("status") in ("reviewed", "gold")}
    return ids


# --------------------------------------------------------------------------- #
# Export
# --------------------------------------------------------------------------- #
def export(args) -> None:
    recs = _recs()
    run = "pilot" if args.pilot else "full"
    if args.ids_file:
        ids = [l.strip() for l in Path(args.ids_file).read_text(encoding="utf-8").splitlines() if l.strip() in recs]
    elif args.pilot:
        ids = [i for i in X.load_json(X.GOLD_FILE, {"recs": {}})["recs"] if i in recs]
    else:
        skip = set() if args.all else _hand_checked()
        ids = [i for i in recs if i not in skip]
    d = EXT / run / "prompts"
    d.mkdir(parents=True, exist_ok=True)
    manifest = X.load_json(EXT / run / "manifest.json", {"batches": {}})
    start = len(manifest["batches"]) if args.ids_file else 0
    if not args.ids_file:
        for f in d.glob("batch_*.txt"):
            f.unlink()
        manifest = {"batches": {}}
    for k in range(0, len(ids), args.batch):
        name = f"batch_{start + k // args.batch + 1:02d}"
        items = [recs[i] for i in ids[k:k + args.batch]]
        (d / f"{name}.txt").write_text(_instructions(name, items), encoding="utf-8")
        manifest["batches"][name] = [r["id"] for r in items]
    manifest["created"] = time.strftime("%Y-%m-%d %H:%M")
    X.save_json(EXT / run / "manifest.json", manifest)
    (EXT / run / "replies").mkdir(exist_ok=True)
    print(f"{len(ids)} recs -> {len(manifest['batches'])} batch file(s) in {d.relative_to(ROOT)}")
    print(f"Paste each file into the chat; save each reply as a .txt in {(EXT / run / 'replies').relative_to(ROOT)}")


# --------------------------------------------------------------------------- #
# Import
# --------------------------------------------------------------------------- #
def _parse(text: str) -> dict | None:
    blocks = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    for cand in blocks + [text[text.find("{"): text.rfind("}") + 1]]:
        try:
            d = json.loads(cand)
            if isinstance(d, dict):
                return d.get("results", d)
        except json.JSONDecodeError:
            continue
    return None


def import_(args) -> None:
    recs = _recs()
    run = "pilot" if args.pilot else "full"
    manifest = X.load_json(EXT / run / "manifest.json", {"batches": {}})
    expected = {i for ids in manifest["batches"].values() for i in ids}
    files = sorted((EXT / run / "replies").glob("*.txt")) + sorted((EXT / run / "replies").glob("*.json"))
    if not files:
        sys.exit(f"No replies in {(EXT / run / 'replies').relative_to(ROOT)}")
    results, unparsed, unmodelled = {}, [], []
    for f in files:
        data = _parse(f.read_text(encoding="utf-8"))
        if data is None:
            unparsed.append(f.name)
            continue
        for rid, v in data.items():
            if rid not in recs:
                print(f"  {f.name}: unknown id {rid!r} (ignored)")
                continue
            raw = (v or {}).get("rules", []) if isinstance(v, dict) else v
            for r in raw if isinstance(raw, list) else []:
                for u in (r.get("unmodelled") or []) if isinstance(r, dict) else []:
                    unmodelled.append((rid, str(u)))
            rules, errors = X.validate(raw)
            errors += X.check_against_text(recs[rid], rules)
            results[rid] = {"status": "failed" if errors else "llm", "rules": rules, "model": args.model,
                            "source": f"external:{f.name}", **({"errors": errors} if errors else {})}

    missing = sorted(expected - set(results))
    failed = sorted(r for r, v in results.items() if v["status"] == "failed")
    (EXT / run / "retry_ids.txt").write_text("\n".join(missing + failed) + "\n", encoding="utf-8")
    md = ["# Conditions the model could not express with variables.py\n",
          "Recurring items here are candidates for new variables (driven by the guidelines, not the benchmark).\n"]
    md += [f"- **{rid}**: {u}" for rid, u in unmodelled]
    (EXT / run / "unmodelled.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"Parsed {len(results)} recs from {len(files) - len(unparsed)} file(s)"
          + (f"; could not parse: {unparsed}" if unparsed else ""))
    print(f"  ok {len(results) - len(failed)}, failed validation {len(failed)}, missing from replies {len(missing)}, "
          f"unmodelled conditions {len(unmodelled)}")
    for rid in failed[:15]:
        print(f"  FAILED {rid}: {results[rid]['errors'][0]}")
    if missing or failed:
        print(f"  -> {(EXT / run / 'retry_ids.txt').relative_to(ROOT)}; re-send with: "
              f"python src/kg/external_extract.py export {'--pilot ' if args.pilot else ''}--ids-file "
              f"data/external/{run}/retry_ids.txt")

    if args.pilot:
        gold = X.load_json(X.GOLD_FILE, {"recs": {}})["recs"]
        gold = {rid: X.validate(g["rules"])[0] for rid, g in gold.items()}
        scores = {rid: X.score_rec(results[rid]["rules"], gold[rid]) for rid in gold if rid in results}
        X.save_json(X.pilot_file(args.model), {"model": args.model, "backend": "external-chat",
                                               "results": results, "scores": scores})
        X.report(scores)
        print(f"\nSaved {X.pilot_file(args.model).relative_to(ROOT)} — compare with the Qwen pilot.")
        return

    out = X.load_json(X.OUT_FILE, {"schema_version": X.SCHEMA_VERSION, "recs": {}})
    n = 0
    for rid, v in results.items():
        if out["recs"].get(rid, {}).get("status") in ("reviewed", "gold"):
            continue
        out["recs"][rid] = v
        n += 1
    X.save_json(X.OUT_FILE, out)
    st: dict[str, int] = {}
    for v in out["recs"].values():
        st[v["status"]] = st.get(v["status"], 0) + 1
    print(f"Merged {n} recs into {X.OUT_FILE.relative_to(ROOT)} -> status {st}")
    print("Next: python src/kg/apply_reviews.py && python src/kg/graph.py")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export")
    e.add_argument("--pilot", action="store_true", help="only the gold recs (score the model first)")
    e.add_argument("--batch", type=int, default=25)
    e.add_argument("--ids-file", help="only these ids (e.g. retry_ids.txt); adds new batch files")
    e.add_argument("--all", action="store_true", help="include recs that already have hand-checked rules")
    i = sub.add_parser("import")
    i.add_argument("--pilot", action="store_true")
    i.add_argument("--model", required=True, help='name/version shown in the chat, e.g. "gemini-2.5-pro"')
    args = ap.parse_args()
    export(args) if args.cmd == "export" else import_(args)


if __name__ == "__main__":
    main()