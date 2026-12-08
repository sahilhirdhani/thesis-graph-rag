"""
external_judge.py — grade the saved answers with a different, stronger model through its chat app
(Gemini, Claude, ...), so the systems are not graded by the model that wrote the answers.

Same rubric as the built-in judge (score_answers.JUDGE_SYSTEM), same reference answer per run.
The external judge is BLIND to the system: every run gets an anonymous id (J001, J002, ...), and the
runs of all four systems are shuffled together (fixed seed), so the judge cannot tell B1 from B4.
The key from id to run file is kept in a separate file that is never pasted.

1. Export the batches:
       python src/eval/external_judge.py export --cases benchmark
   -> data/eval/judge/<cases>/batch_01.md, batch_02.md, ...   (paste each into the chat app)
      data/eval/judge/<cases>/key.json                          (do NOT paste)

   After re-running some systems, export only the runs this judge has not graded yet:
       python src/eval/external_judge.py export --cases benchmark --only-new --name gemini-2.5-pro
   (every export deletes the old batch/reply files: the anonymous ids change each time)

2. Paste batch_01.md into a NEW chat (one chat per batch, so earlier answers do not influence later
   ones). Copy the model's JSON reply into data/eval/judge/<cases>/reply_01.txt, and so on.

3. Import:
       python src/eval/external_judge.py import --cases benchmark --name gemini-2.5-pro
   -> stores {"score", "reason", "model"} under run["judge_external"]["gemini-2.5-pro"] in each run file
      (the Qwen judgement under run["judge"] is kept).

   To read the judge's reasons for low scores:
       python src/eval/external_judge.py show --cases benchmark --name gemini-2.5-pro --systems ours no_ask

4. Score with it:
       python src/eval/score_answers.py --cases benchmark --judge-source gemini-2.5-pro
   The report then uses the external judge's scores and also shows how often Qwen agreed with it.

Write down for the thesis: the model name and version shown in the app, and the date.
Chat apps do not let you set temperature/seed, so note that the grading is a single pass.

Location: <project>/src/eval/external_judge.py
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("eval", "engine", "ingest", "kg")]
from run_benchmark import CASE_FILES, SYSTEMS  # noqa: E402
from score_answers import JUDGE_SYSTEM, reference  # noqa: E402

OUT = ROOT / "data" / "eval" / "judge"
SEED = 20261207

FORMAT = """
You will grade {n} answers below, each independently, with the rubric above. The answers come from
different systems in random order; judge each on its own.

Also mark "specific" for each answer (independent of the score):
  1 = the answer tells the clinician what to do for THIS patient as one recommendation (it may cite
      several guidelines that agree, or add a caveat);
  0 = the answer leaves the decision open: "if the patient has X do A, otherwise B", only lists
      options or guideline positions without concluding, or declines to answer.

Reply with ONLY a JSON array, one object per item, in the same order:
[{{"id": "J001", "score": 0|1|2, "specific": 0|1, "reason": "<one sentence>"}}, ...]
No text before or after the JSON.
"""


def _runs(cases_name: str) -> list[tuple[Path, dict]]:
    root = ROOT / "results" / cases_name
    out = []
    for s in SYSTEMS:
        for p in sorted((root / s).glob("*.json")) if (root / s).exists() else []:
            try:
                r = json.loads(p.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):   # being written by a running benchmark: skip for now
                continue
            if r.get("status") == "ok":
                out.append((p, r))
    return out


def export(cases_name: str, batch: int, skip_judged_by: str | None = None) -> None:
    cases = {c["case_id"]: c for c in json.loads(CASE_FILES[cases_name].read_text(encoding="utf-8"))["cases"]}
    runs = _runs(cases_name)
    if skip_judged_by:      # only runs this judge has not graded yet (e.g. after re-running some systems)
        runs = [(p, r) for p, r in runs if skip_judged_by not in (r.get("judge_external") or {})]
        if not runs:
            sys.exit(f"Nothing new to grade: every run already has a '{skip_judged_by}' judgement.")
    if not runs:
        sys.exit(f"No runs in results/{cases_name}. Run run_benchmark.py first.")
    random.Random(SEED).shuffle(runs)
    d = OUT / cases_name
    d.mkdir(parents=True, exist_ok=True)
    for old in list(d.glob("batch_*.md")) + list(d.glob("reply_*.txt")):   # ids change with every export
        old.unlink()
    key, items = {}, []
    for i, (p, r) in enumerate(runs, 1):
        jid = f"J{i:03d}"
        key[jid] = str(p.relative_to(ROOT))
        case = cases[r["case_id"]]
        added = f"\nThe clinician later added: {r['simulated_reply']}" if r.get("simulated_reply") else ""
        items.append(f"### {jid}\nQuestion: {case['query']}{added}\n\nReference answer: {reference(case, r)}\n\n"
                     f"Answer to grade: {r.get('answer', '').strip()}\n")
    nb = 0
    for nb, start in enumerate(range(0, len(items), batch), 1):
        chunk = items[start:start + batch]
        text = ("# Grading task\n\n" + JUDGE_SYSTEM.replace('Return JSON {"score": 0|1|2, "reason": "<one sentence>"}.', "")
                + FORMAT.format(n=len(chunk)) + "\n---\n\n" + "\n---\n\n".join(chunk))
        (d / f"batch_{nb:02d}.md").write_text(text, encoding="utf-8")
    (d / "key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(f"{len(items)} runs -> {nb} batches in {d.relative_to(ROOT)} (paste batch_XX.md, save the reply as reply_XX.txt)")


def _parse(text: str) -> list[dict]:
    m = re.search(r"\[.*\]", text, flags=re.S)
    if not m:
        raise ValueError("no JSON array found")
    return json.loads(m.group(0))


def do_import(cases_name: str, name: str) -> None:
    d = OUT / cases_name
    key = json.loads((d / "key.json").read_text(encoding="utf-8"))
    got, problems = {}, []
    for f in sorted(d.glob("reply_*.txt")):
        try:
            for it in _parse(f.read_text(encoding="utf-8")):
                if it.get("id") in key and it.get("score") in (0, 1, 2):
                    got[it["id"]] = it
                else:
                    problems.append(f"{f.name}: bad item {it}")
        except (ValueError, json.JSONDecodeError) as e:
            problems.append(f"{f.name}: {e}")
    for jid, it in got.items():
        p = ROOT / key[jid]
        r = json.loads(p.read_text(encoding="utf-8"))
        spec = it.get("specific")
        r.setdefault("judge_external", {})[name] = {"model": name, "score": int(it["score"]),
                                                   "specific": int(spec) if spec in (0, 1, "0", "1") else None,
                                                   "reason": it.get("reason", ""), "item": jid}
        p.write_text(json.dumps(r, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    missing = sorted(set(key) - set(got))
    print(f"imported {len(got)}/{len(key)} judgements as '{name}'")
    if missing:
        print(f"missing {len(missing)}: {', '.join(missing[:20])}{' ...' if len(missing) > 20 else ''}")
    for pr in problems:
        print("  problem:", pr)


def show(cases_name: str, name: str, systems: list[str], max_score: int) -> None:
    """Print the external judge's reasons for every run it scored <= max_score (to see what went wrong)."""
    for p, r in _runs(cases_name):
        if systems and r["system"] not in systems:
            continue
        ext = (r.get("judge_external") or {}).get(name)
        if not ext or ext["score"] > max_score:
            continue
        q = (r.get("judge") or {}).get("score")
        print(f"\n{r['system']:8s} {p.stem:22s} {name}={ext['score']}  qwen={q}  [{r.get('branch') or ''}]")
        if r.get("simulated_reply"):
            print(f"  reply : {r['simulated_reply'][:200]}")
        print(f"  reason: {ext['reason']}")
        print(f"  answer: {r.get('answer', '')[:400]}")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["export", "import", "show"])
    ap.add_argument("--systems", nargs="*", default=[], help="show: only these systems")
    ap.add_argument("--max-score", type=int, default=1, help="show: runs scored at most this (default 1)")
    ap.add_argument("--cases", choices=list(CASE_FILES), default="dev")
    ap.add_argument("--batch", type=int, default=15, help="answers per paste (default 15)")
    ap.add_argument("--name", help="judge name, e.g. gemini-2.5-pro (import/show; export with --only-new)")
    ap.add_argument("--only-new", action="store_true",
                    help="export: only runs not yet graded by --name (after re-running a system)")
    a = ap.parse_args()
    if a.action == "export":
        export(a.cases, a.batch, a.name if a.only_new else None)
    else:
        if not a.name:
            sys.exit("--name is required (e.g. --name gemini-2.5-pro)")
        if a.action == "import":
            do_import(a.cases, a.name)
        else:
            show(a.cases, a.name, a.systems, a.max_score)


if __name__ == "__main__":
    main()