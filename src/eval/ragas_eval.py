"""
ragas_eval.py — RAGAS scores for the saved runs: how good the CONTEXT given to the answering LLM was
(context recall / precision) and how well the ANSWER uses it (faithfulness, factual correctness).

Runs AFTER the benchmark, on the saved run files; the pipeline itself is not touched.

What counts as "context" (what the answering LLM saw):
    B1 LLM only   none -> only factual correctness is scored
    B2 RAG        the retrieved passages, in rank order (rag.py: "retrieved" ids -> data/index/items.jsonl)
    B3 / B4       the evidence pack of the final step, split into its items in order (rules that apply,
                  rules that depend on unknown facts, rules that do not apply, conflicts, rationale,
                  other retrieved text). For B3/B4 this measures retrieval AND the graph step together.

Metrics (RAGAS 0.2):
    context_recall      share of the reference answer's claims that the context supports
    context_precision   whether the context items useful for the reference come first (rank-aware)
    faithfulness        share of the answer's claims supported by the context (no hallucination)
    factual_correctness claim-level F1 of the answer against the reference answer
    answer_precision    claim-level PRECISION of the answer against the reference: the share of the answer's
                        claims that the reference supports. Taken from the SAME factual-correctness call (the
                        F1 is built from this precision and the recall), so it costs no extra LLM calls. An answer that lists every option ("if X do A,
                        otherwise B") carries claims the patient-specific reference does not, so it scores
                        lower. Automatic counterpart of the judge's "specific" mark. Added before benchmark2.
    id_context_recall   (no LLM) share of the benchmark's gold guideline sections present in the context
The reference answer is the same one the judge uses (score_answers.reference): the branch outcome for B4
branch runs, otherwise the case's full expected answer. B4 questions include the clarifying dialogue.

Results are cached per run file and metric in results/<cases>/ragas_cache.json (safe to stop and resume).
Outputs: results/<cases>/ragas_scores.csv (one row per run) and ragas_report.md (per system, per case:
B4 = mean over the case's own branches, or its "I don't know" run — the same rule as score_answers).

The RAGAS evaluator LLM:
    --llm ollama:qwen2.5:7b          local (default). Same model family as the systems: biased, and a 7B
                                     model often fails RAGAS's structured prompts (those runs count as missing).
    --llm gemini:gemini-2.0-flash    Google AI Studio API (set GOOGLE_API_KEY). Preferred if you have a key.
Report which one you used.

Install in a SEPARATE virtual environment (keeps the frozen pipeline environment untouched):
    python -m venv .venv-ragas
    .venv-ragas\\Scripts\\activate
    pip install -r requirements_ragas.txt
Run:
    python src/eval/ragas_eval.py --cases dev --limit 5          (try it first)
    python src/eval/ragas_eval.py --cases benchmark

Location: <project>/src/eval/ragas_eval.py
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("eval", "engine", "ingest", "kg")]
from run_benchmark import CASE_FILES, SYSTEMS  # noqa: E402
from score_answers import SYSTEM_LABEL, cited, gold_passages, reference  # noqa: E402

METRICS = ["context_recall", "context_precision", "faithfulness", "factual_correctness", "answer_precision"]
NEEDS_CONTEXT = {"context_recall", "context_precision", "faithfulness"}
MAX_CONTEXTS = 25            # an evidence pack can list many exceptions; keep the first items (the answer's basis)


# --------------------------------------------------------------------------- #
# Contexts
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# RAGAS
# --------------------------------------------------------------------------- #
def make_metrics(llm_spec: str):
    import numpy as np
    from ragas.llms import LangchainLLMWrapper
    from ragas.metrics import FactualCorrectness, Faithfulness, LLMContextPrecisionWithReference, LLMContextRecall
    from ragas.metrics._factual_correctness import fbeta_score

    class FactualCorrectnessPR(FactualCorrectness):
        """RAGAS FactualCorrectness (F1 mode, same steps as ragas 0.2.15) that also keeps the precision of
        the same claim check in .last_precision, so answer_precision needs no second evaluation."""
        last_precision = None

        async def _single_turn_ascore(self, sample, callbacks):
            self.last_precision = None
            response_claims = await self.decompose_claims(sample.response, callbacks)
            reference_response = await self.verify_claims(premise=sample.reference,
                                                          hypothesis_list=response_claims, callbacks=callbacks)
            reference_claims = await self.decompose_claims(sample.reference, callbacks)
            response_reference = await self.verify_claims(premise=sample.response,
                                                          hypothesis_list=reference_claims, callbacks=callbacks)
            tp, fp, fn = sum(reference_response), sum(~reference_response), sum(~response_reference)
            self.last_precision = float(np.round(tp / (tp + fp + 1e-8), 2))
            return np.round(fbeta_score(tp, fp, fn, self.beta), 2)

    kind, _, model = llm_spec.partition(":")
    if kind == "ollama":
        from langchain_ollama import ChatOllama
        chat = ChatOllama(model=model, temperature=0, num_ctx=int(os.environ.get("RAGAS_NUM_CTX", "8192")),
                          base_url=os.environ.get("OLLAMA_HOST", "http://localhost:11434"))
    elif kind == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI
        if not os.environ.get("GOOGLE_API_KEY"):
            sys.exit("Set GOOGLE_API_KEY (Google AI Studio) to use --llm gemini:...")
        chat = ChatGoogleGenerativeAI(model=model, temperature=0)
    else:
        sys.exit("--llm must be ollama:<model> or gemini:<model>")
    llm = LangchainLLMWrapper(chat)
    return {"context_recall": LLMContextRecall(llm=llm),
            "context_precision": LLMContextPrecisionWithReference(llm=llm),
            "faithfulness": Faithfulness(llm=llm),
            "factual_correctness": FactualCorrectnessPR(llm=llm)}


def score_one(metric, sample) -> float | None:
    try:
        v = metric.single_turn_score(sample)
    except Exception as e:                          # noqa: BLE001 — a failed structured output = missing
        print(f"      {metric.name}: failed ({type(e).__name__}: {str(e)[:80]})")
        return None
    return None if v is None or (isinstance(v, float) and math.isnan(v)) else round(float(v), 3)


# --------------------------------------------------------------------------- #
# Aggregation (same per-case rule as score_answers.case_scores)
# --------------------------------------------------------------------------- #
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


def report(rows: list[dict], cases_name: str, llm_spec: str) -> str:
    keys = ["id_context_recall"] + METRICS
    L = [f"# RAGAS results on `{cases_name}`\n", f"Evaluator LLM: `{llm_spec}`. Per case (each question counts once; "
         "B4 = mean over its own branches or its 'I don't know' run). B1 has no context, so only factual "
         "correctness and answer precision apply. For B3/B4 the context is the evidence pack, i.e. retrieval + graph.\n",
         "| System | Cases | ID context recall | Context recall | Context precision | Faithfulness | "
         "Factual correctness | Answer precision | Failed RAGAS calls |", "|---|---|---|---|---|---|---|---|---|"]
    fmt = lambda v: "–" if v is None else f"{v:.2f}"
    for s in SYSTEMS:
        rs = [r for r in rows if r["system"] == s]
        if not rs:
            continue
        calls = [m for m in METRICS if m != "answer_precision"]                  # answer_precision = same call
        failed = sum(1 for r in rs for m in calls if m in r and r[m] is None)    # computed, but no usable output
        total = sum(1 for r in rs for m in calls if m in r)
        L.append(f"| {SYSTEM_LABEL[s]} | {len({r['case_id'] for r in rs})} | " +
                 " | ".join(fmt(per_case(rs, k)) for k in keys) + f" | {failed}/{total} |")
    L += ["\nFailed calls are left out of the means (the evaluator LLM did not return a usable structured answer)."]
    return "\n".join(L) + "\n"


# --------------------------------------------------------------------------- #
def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", choices=list(CASE_FILES), default="dev")
    ap.add_argument("--llm", default="ollama:qwen2.5:7b", help="ollama:<model> or gemini:<model>")
    ap.add_argument("--systems", nargs="*", default=SYSTEMS)
    ap.add_argument("--metrics", nargs="*", default=METRICS, choices=METRICS)
    ap.add_argument("--limit", type=int, help="only the first N runs (to try it out)")
    ap.add_argument("--report-only", action="store_true", help="no new RAGAS calls; rebuild the report from the cache")
    args = ap.parse_args()

    root = ROOT / "results" / args.cases
    cases = {c["case_id"]: c for c in json.loads(CASE_FILES[args.cases].read_text(encoding="utf-8"))["cases"]}
    cache_p = root / "ragas_cache.json"
    cache = json.loads(cache_p.read_text(encoding="utf-8")) if cache_p.exists() else {}
    metrics = None if args.report_only else make_metrics(args.llm)
    from ragas import SingleTurnSample

    # answer_precision comes out of the factual_correctness call: one evaluation gives every metric
    to_compute = [m for m in METRICS if m != "answer_precision" and
                  (m in args.metrics or (m == "factual_correctness" and "answer_precision" in args.metrics))]
    files = [p for s in args.systems for p in sorted((root / s).glob("*.json"))] if root.exists() else []
    files = files[:args.limit] if args.limit else files
    rows = []
    for n, p in enumerate(files, 1):
        run = json.loads(p.read_text(encoding="utf-8"))
        if run.get("status") != "ok":
            continue
        case = cases[run["case_id"]]
        ctx = contexts(run)
        row = {"system": run["system"], "case_id": run["case_id"], "run": p.stem, "branch": run.get("branch") or "",
               "branch_source": run.get("branch_source") or "", "n_contexts": len(ctx),
               "id_context_recall": id_context_recall(case, ctx)}
        sample = SingleTurnSample(user_input=user_input(run), response=run.get("answer", "") or "",
                                  retrieved_contexts=ctx or [""], reference=reference(case, run))
        key = f"{args.cases}/{run['system']}/{p.stem}|{args.llm}"
        done = cache.setdefault(key, {})
        new = False
        for m in to_compute:
            if m in NEEDS_CONTEXT and not ctx:
                continue
            # factual_correctness also yields answer_precision; redo it once if an older cache lacks that
            missing = m not in done or (m == "factual_correctness" and "answer_precision" not in done)
            if missing and metrics is not None:
                t0 = time.time()
                done[m] = score_one(metrics[m], sample)
                if m == "factual_correctness":
                    done["answer_precision"] = metrics[m].last_precision if done[m] is not None else None
                new = True
                extra = f"  precision {done.get('answer_precision')}" if m == "factual_correctness" else ""
                print(f"  [{n}/{len(files)}] {run['system']:8s} {p.stem:22s} {m:20s} {done[m]}{extra}  ({time.time() - t0:.0f}s)")
        for m in args.metrics:
            if m in done:
                row[m] = done[m]
        if new:
            cache_p.write_text(json.dumps(cache, indent=1), encoding="utf-8")
        rows.append(row)

    with (root / "ragas_scores.csv").open("w", newline="", encoding="utf-8") as f:
        cols = ["system", "case_id", "run", "branch", "branch_source", "n_contexts", "id_context_recall"] + METRICS
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    (root / "ragas_report.md").write_text(report(rows, args.cases, args.llm), encoding="utf-8")
    print(report(rows, args.cases, args.llm))
    print(f"Saved {root.relative_to(ROOT)}/ragas_scores.csv and ragas_report.md")


if __name__ == "__main__":
    main()