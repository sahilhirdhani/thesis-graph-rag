"""
ragas_chat.py — RAGAS metrics with Gemini (or another model) through its CHAT APP, the same way as
external_judge.py: paste batches, save the replies, import. No API key, no ragas library.

The model does the language steps RAGAS's own prompts do (split texts into claims, check each claim,
judge each context item); the scores are then computed in code with the RAGAS formulas:

    faithfulness        share of the answer's claims supported by the retrieved context
    answer_precision    share of the answer's claims supported by the reference answer
                        (an answer that lists every option carries claims the reference does not)
    factual_correctness F1 of answer_precision and the share of reference claims found in the answer
    context_recall      share of the reference answer's claims supported by the context
    context_precision   rank-aware: mean of precision@k over the context items judged useful
                        (RAGAS context precision with reference)
    id_context_recall   (no model) share of the case's gold guideline sections present in the context

Context = what the answering LLM saw: B2 the retrieved passages, B3/B4 the final evidence pack split
into items (split_evidence below). B1 has none (only answer_precision / factual_correctness).
Reference = the same reference the judge uses. Question = the query plus B4's clarifying dialogue.
Runs are shuffled across systems with anonymous ids (R001, ...), as for the judge. B4's generated
simulated-answer runs (__g*) are left out by default: the per-case scores do not use them.
State in the thesis: "RAGAS metric definitions, judgements by <model> via its chat interface".

1. python src/eval/ragas_chat.py export --cases benchmark2
   -> data/eval/ragas_chat/<cases>/batch_01.md ... (paste each into a NEW chat), key.json (do not paste)
2. save each JSON reply as reply_01.txt, reply_02.txt, ... in the same folder
3. python src/eval/ragas_chat.py import --cases benchmark2 --name gemini-4-hydrogen
   -> results/<cases>/ragas_chat.json, ragas_chat_scores.csv, ragas_chat_report.md
   Re-running import is safe; missing or malformed items are listed. To redo only those:
   python src/eval/ragas_chat.py export --cases benchmark2 --only-new --name gemini-4-hydrogen

Location: <project>/src/eval/ragas_chat.py
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("eval", "engine", "ingest", "kg")]
from run_benchmark import CASE_FILES, SYSTEMS  # noqa: E402
from score_answers import SYSTEM_LABEL, cited, gold_passages, reference  # noqa: E402

OUT = ROOT / "data" / "eval" / "ragas_chat"
SEED = 20261208
METRICS = ["id_context_recall", "context_recall", "context_precision", "faithfulness",
           "factual_correctness", "answer_precision"]

# --- context helpers (self-contained; formerly in ragas_eval.py) ---
MAX_CONTEXTS = 25            # an evidence pack can list many exceptions; keep the first items (the answer's basis)



_ITEMS = None


def _items() -> dict:
    global _ITEMS
    if _ITEMS is None:
        p = ROOT / "data" / "index" / "items.jsonl"
        _ITEMS = {json.loads(l)["id"]: json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()}
    return _ITEMS


def split_evidence(pack: str) -> list[str]:
    """Evidence pack -> list of items, each prefixed with its section heading
    ("APPLIES TO THIS CASE: [NICE NG203 1.6.7] ...")."""
    out, section, cur = [], "", []

    def flush():
        if cur:
            out.append((f"{section}: " if section else "") + "\n".join(cur).strip())
            cur.clear()

    for line in pack.splitlines():
        s = line.rstrip()
        if not s.strip():
            flush()
            continue
        if re.match(r"^[A-Z][A-Z /'\-]+(\([^)]*\))?:\s*$", s.strip()):      # "DOES NOT APPLY ... (a stated fact ...):"
            flush()
            section = s.strip().rstrip(":")
        elif re.match(r"^(EXCEPTION|DISAGREEMENT|COVERAGE|EDITION|ASSUMPTIONS|CAVEATS)", s.strip()):
            flush()                                       # a self-contained line: no section prefix
            section = ""
            cur.append(s.strip())
        elif re.match(r"^(\[|- If )", s.strip()):
            flush()
            cur.append(s.strip())
        else:
            cur.append(s.strip())
    flush()
    return [c for c in out if len(c) > 20][:MAX_CONTEXTS]


def contexts(run: dict) -> list[str]:
    if run["system"] == "llm_only":
        return []
    if run["system"] == "rag":
        items = _items()
        return [f"{it.get('title', '')}\n{it['text']}" for i in run.get("retrieved", []) if (it := items.get(i))]
    steps = [e for e in run.get("log", []) if e.get("event") == "step" and e.get("evidence")]
    return split_evidence(steps[-1]["evidence"]) if steps else []


def user_input(run: dict) -> str:
    q = run["query"]
    for t in run.get("turns", []):
        q += f"\nClarifying question: {t['question']}\nClinician's answer: {t['reply']}"
    return q


def id_context_recall(case: dict, ctx: list[str]) -> float | None:
    text = "\n".join(ctx)
    flags = [cited(g, s, text) for g, s in gold_passages(case)]
    flags = [f for f in flags if f is not None]
    return round(sum(flags) / len(flags), 3) if flags and text else None



def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 3) if xs else None


def per_case(rows: list[dict], key: str) -> float | None:
    by_case: dict[str, list[dict]] = {}
    for r in rows:
        by_case.setdefault(r["case_id"], []).append(r)
    vals = []
    for rc in by_case.values():
        branch = [r for r in rc if r["branch_source"] == "case"]
        gen = [r for r in rc if r["branch_source"] == "generated"]
        use = branch or [r for r in gen if r["branch"] == "unknown"] or [r for r in rc if r["branch_source"] != "generated"] or rc
        vals.append(_mean([r.get(key) for r in use]))
    return _mean(vals)



TASK = """# Evaluation task (RAGAS-style)

For each item below you get a QUESTION, numbered CONTEXT items (what the answering system was given;
some items have none), a REFERENCE answer, and the ANSWER produced by a system. Items come from
different systems in random order; evaluate each on its own and do not compare them.

For each item:
1. answer_claims: split the ANSWER into its atomic factual claims (at most 10; skip greetings and
   filler; a citation alone is not a claim). For each claim give
     "ctx": 1 if the CONTEXT items support it, else 0 (null if the item has no context),
     "ref": 1 if the REFERENCE supports it, else 0.
2. reference_claims: split the REFERENCE into its atomic claims (at most 10). For each give
     "ctx": 1 if the CONTEXT items support it, else 0 (null if the item has no context),
     "ans": 1 if the ANSWER states it (same meaning, any wording), else 0.
3. context_useful: for each context item C1, C2, ... in order, 1 if it contains information that
   helps to arrive at the REFERENCE answer, else 0 ([] if the item has no context).
"Supports" means the claim follows from the text; general medical knowledge does not count.
Keep each claim under 15 words.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "R001",
  "answer_claims": [{"claim": "...", "ctx": 1, "ref": 0}],
  "reference_claims": [{"claim": "...", "ctx": 1, "ans": 1}],
  "context_useful": [1, 0, 1]}, ...]
No text before or after the JSON.
"""


def _runs(cases_name: str, include_generated: bool) -> list[tuple[Path, dict]]:
    root = ROOT / "results" / cases_name
    out = []
    for s in SYSTEMS:
        for p in sorted((root / s).glob("*.json")) if (root / s).exists() else []:
            if not include_generated and re.search(r"__g\d+$", p.stem):
                continue
            try:
                r = json.loads(p.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                continue
            if r.get("status") == "ok":
                out.append((p, r))
    return out


def _store_path(cases_name: str) -> Path:
    return ROOT / "results" / cases_name / "ragas_chat.json"


def _load_store(cases_name: str) -> dict:
    p = _store_path(cases_name)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def export(cases_name: str, batch: int, include_generated: bool, only_new: str | None) -> None:
    cases = {c["case_id"]: c for c in json.loads(CASE_FILES[cases_name].read_text(encoding="utf-8"))["cases"]}
    runs = _runs(cases_name, include_generated)
    if only_new:
        store = _load_store(cases_name)
        runs = [(p, r) for p, r in runs if only_new not in store.get(str(p.relative_to(ROOT)), {})]
        if not runs:
            sys.exit(f"Nothing new: every run already has a '{only_new}' evaluation.")
    if not runs:
        sys.exit(f"No runs in results/{cases_name}.")
    random.Random(SEED).shuffle(runs)
    d = OUT / cases_name
    d.mkdir(parents=True, exist_ok=True)
    for old in list(d.glob("batch_*.md")) + list(d.glob("reply_*.txt")):
        old.unlink()
    key, items = {}, []
    for i, (p, r) in enumerate(runs, 1):
        rid = f"R{i:03d}"
        ctx = contexts(r)
        key[rid] = {"file": str(p.relative_to(ROOT)), "n_contexts": len(ctx)}
        ctx_txt = "\n\n".join(f"[C{k}] {c}" for k, c in enumerate(ctx, 1)) if ctx else "(no context)"
        items.append(f"### {rid}\nQUESTION:\n{user_input(r)}\n\nCONTEXT ({len(ctx)} items):\n{ctx_txt}\n\n"
                     f"REFERENCE:\n{reference(cases[r['case_id']], r)}\n\nANSWER:\n{(r.get('answer') or '').strip()}\n")
    nb = 0
    for nb, start in enumerate(range(0, len(items), batch), 1):
        chunk = items[start:start + batch]
        (d / f"batch_{nb:02d}.md").write_text(TASK + f"\nThere are {len(chunk)} items.\n\n---\n\n" +
                                              "\n---\n\n".join(chunk), encoding="utf-8")
    (d / "key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(f"{len(items)} runs -> {nb} batches in {d.relative_to(ROOT)} "
          f"(paste each batch_XX.md into a new chat, save the JSON reply as reply_XX.txt)")


def _flag(v):
    return None if v is None else (1 if v in (1, "1", True) else 0)


def scores_from(item: dict, n_ctx: int) -> dict:
    """RAGAS formulas on the model's claim judgements."""
    a = item.get("answer_claims") or []
    rc = item.get("reference_claims") or []
    has_ctx = n_ctx > 0
    prec = _mean([_flag(c.get("ref")) for c in a])
    rec = _mean([_flag(c.get("ans")) for c in rc])
    f1 = None if prec is None or rec is None else (round(2 * prec * rec / (prec + rec), 3) if prec + rec else 0.0)
    out = {"answer_precision": prec, "factual_recall": rec, "factual_correctness": f1,
           "faithfulness": _mean([_flag(c.get("ctx")) for c in a]) if has_ctx else None,
           "context_recall": _mean([_flag(c.get("ctx")) for c in rc]) if has_ctx else None,
           "context_precision": None}
    useful = [_flag(v) or 0 for v in (item.get("context_useful") or [])][:n_ctx]
    if has_ctx and useful:
        hits, total = 0, 0.0
        for k, v in enumerate(useful, 1):
            if v:
                hits += 1
                total += hits / k                          # precision@k at each useful item
        out["context_precision"] = round(total / hits, 3) if hits else 0.0
    return out


def _parse(text: str) -> list[dict]:
    m = re.search(r"\[.*\]", text, flags=re.S)
    if not m:
        raise ValueError("no JSON array found")
    return json.loads(m.group(0))


def do_import(cases_name: str, name: str) -> None:
    d = OUT / cases_name
    key = json.loads((d / "key.json").read_text(encoding="utf-8"))
    store = _load_store(cases_name)
    got, problems = 0, []
    for f in sorted(d.glob("reply_*.txt")):
        try:
            items = _parse(f.read_text(encoding="utf-8"))
        except (ValueError, json.JSONDecodeError) as e:
            problems.append(f"{f.name}: {e}")
            continue
        for it in items:
            k = key.get(it.get("id"))
            if not k or not isinstance(it.get("answer_claims"), list):
                problems.append(f"{f.name}: bad item {str(it)[:80]}")
                continue
            if k["n_contexts"] and len(it.get("context_useful") or []) != k["n_contexts"]:
                problems.append(f"{f.name}: {it['id']} context_useful has {len(it.get('context_useful') or [])} "
                                f"values for {k['n_contexts']} contexts (scored on what was given)")
            store.setdefault(k["file"], {})[name] = {"item": it["id"], "raw": it, **scores_from(it, k["n_contexts"])}
            got += 1
    _store_path(cases_name).write_text(json.dumps(store, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"imported {got}/{len(key)} items as '{name}' -> results/{cases_name}/ragas_chat.json")
    for pr in problems:
        print("  problem:", pr)
    report(cases_name, name)


def report(cases_name: str, name: str) -> None:
    cases = {c["case_id"]: c for c in json.loads(CASE_FILES[cases_name].read_text(encoding="utf-8"))["cases"]}
    store = _load_store(cases_name)
    rows = []
    for p, r in _runs(cases_name, include_generated=True):
        ev = store.get(str(p.relative_to(ROOT)), {}).get(name)
        if not ev:
            continue
        rows.append({"system": r["system"], "case_id": r["case_id"], "run": p.stem, "branch": r.get("branch"),
                     "branch_source": r.get("branch_source"),
                     "id_context_recall": id_context_recall(cases[r["case_id"]], contexts(r)),
                     **{m: ev.get(m) for m in METRICS if m != "id_context_recall"},
                     "factual_recall": ev.get("factual_recall")})
    if not rows:
        sys.exit("nothing imported yet")
    root = ROOT / "results" / cases_name
    with (root / "ragas_chat_scores.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    fmt = lambda v: "–" if v is None else f"{v:.2f}"
    L = [f"# RAGAS-style metrics on `{cases_name}`\n",
         f"Judgements by **{name}** via its chat app (claims and context usefulness); scores computed with the "
         "RAGAS formulas in src/eval/ragas_chat.py. Per case (B4: mean over its own branches or its 'I don't know' "
         "run). B1 has no context. For B3/B4 the context is the evidence pack (retrieval + graph).\n",
         "| System | Cases | ID context recall | Context recall | Context precision | Faithfulness | "
         "Factual correctness | Answer precision |", "|---|---|---|---|---|---|---|---|"]
    for s in SYSTEMS:
        rs = [r for r in rows if r["system"] == s]
        if rs:
            L.append(f"| {SYSTEM_LABEL[s]} | {len({r['case_id'] for r in rs})} | " +
                     " | ".join(fmt(per_case(rs, k)) for k in METRICS) + " |")
    (root / "ragas_chat_report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[2:]))
    print(f"\nSaved results/{cases_name}/ragas_chat_scores.csv and ragas_chat_report.md")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["export", "import", "report"])
    ap.add_argument("--cases", choices=list(CASE_FILES), default="benchmark2")
    ap.add_argument("--batch", type=int, default=5, help="runs per paste (default 5; evidence packs are long)")
    ap.add_argument("--name", help="evaluator name, e.g. gemini-4-hydrogen (import/report; export with --only-new)")
    ap.add_argument("--only-new", action="store_true", help="export only runs not yet evaluated by --name")
    ap.add_argument("--include-generated", action="store_true", help="also B4's __g* simulated-answer runs")
    a = ap.parse_args()
    if a.action == "export":
        if a.only_new and not a.name:
            sys.exit("--only-new needs --name")
        export(a.cases, a.batch, a.include_generated, a.name if a.only_new else None)
    else:
        if not a.name:
            sys.exit("--name is required")
        (do_import if a.action == "import" else report)(a.cases, a.name)


if __name__ == "__main__":
    main()