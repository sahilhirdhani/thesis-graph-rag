"""
run_benchmark.py — runs the systems on a case file and saves every dialogue.

Systems
    llm_only   B1  LLM alone                                   (src/baselines/llm_only.py)
    rag        B2  retrieve top-k passages + LLM                (src/baselines/rag.py)
    no_ask     B3  knowledge graph, answers without asking      (src/engine/app.py, ask=False)
    ours       B4  knowledge graph + clarifying questions       (src/engine/app.py)

What each system receives: ONLY the case's `query`. Nothing else from the case file
reaches a system. B1-B3 never ask, so they run once per case and are judged against the
case's full expected answer (all its "If ..." outcomes). B4 asks, and a simulated user replies:
  * cases with several `expected_outcomes` branches ("If pregnant ...", "If not ...") are run
    once per branch; the simulated user states that branch's condition as the reply, in a natural
    sentence written once by the LLM and cached in data/eval/simulated_replies.json (simulated_user.py). B4's
    final answer (after its last question) is judged against that branch's outcome.
  * any other case where B4 asks: the system must cope with EVERY answer the user could give.
    It is run once for each answer to its FIRST question that changes the outcome (diabetes
    none / T1 / T2; eGFR below or above a threshold; yes / no), at most MAX_GENERATED, and once
    with "I don't know" — then the answer must cover every possibility. Replies are full sentences
    from fixed templates ("The patient has type 2 diabetes.", simulated_user.py).
After every reply the system re-reads the whole dialogue and runs the pipeline again.
Later questions in a run are answered "I don't know". The user's side is fixed and identical
for every system.

Results: results/<cases>/<system>/<case_id>[__b<n> | __g<n> | __u].json — one file per run. Runs are
resumable: existing files are skipped unless --redo.

Usage (from the project root):
    python src/eval/run_benchmark.py --cases dev                         # all systems on the dev set
    python src/eval/run_benchmark.py --cases benchmark --systems ours no_ask
    python src/eval/run_benchmark.py --cases benchmark --ids CONF_04 RAG_01 --redo
Then: python src/eval/score_answers.py --cases benchmark

Location: <project>/src/eval/run_benchmark.py
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("eval", "engine", "baselines", "ingest", "kg")]

CASE_FILES = {"benchmark": ROOT / "data" / "benchmark_48.json", "dev": ROOT / "data" / "dev" / "dev_cases.json",
              "benchmark2": ROOT / "data" / "benchmark2_48.json"}     # held-out set for v2 (make_benchmark2.py)
SYSTEMS = ["llm_only", "rag", "no_ask", "ours"]
import simulated_user as SU  # noqa: E402

NO_INFO = SU.NO_INFO


# --------------------------------------------------------------------------- #
# Simulated user
# --------------------------------------------------------------------------- #
def branches(case: dict) -> list[str]:
    """The situations of a case that needs clarification — one B4 run per situation, in which the
    simulated clinician states that situation. They are the keys of expected_outcomes, whether written
    as "If eGFR <30" (dev cases) or as a plain condition like "T2D present" (benchmark cases).
    [] for cases that do not need clarification or have no outcomes."""
    outs = case.get("expected_outcomes") or {}
    keys = [k for k in outs if str(k).strip()]
    return keys if case.get("requires_clarification") and keys else []


# --------------------------------------------------------------------------- #
# Running one case
# --------------------------------------------------------------------------- #
MAX_GENERATED = 6          # at most this many simulated answers to the first question of a case


def diverse(combos: list[tuple], n: int) -> list[tuple]:
    """Pick n answer combinations so that every value of every asked fact appears at least once
    if possible (rather than the first n of the product, which vary only the last fact)."""
    picked, seen = [], set()
    while combos and len(picked) < n:
        best = max(combos, key=lambda c: len(set(c) - seen))
        picked.append(best)
        seen |= set(best)
        combos.remove(best)
    return picked


class Runner:
    def __init__(self, model: str | None, num_ctx: int, timeout: int):
        from llm import Ollama
        self.llm = Ollama(model, num_ctx=num_ctx, timeout=timeout)
        self._graph = self._retriever = None

    @property
    def graph(self):
        if self._graph is None:
            import evaluator as E
            self._graph = E.Graph()
        return self._graph

    @property
    def retriever(self):
        if self._retriever is None:
            from build_index import Retriever
            self._retriever = Retriever()
        return self._retriever

    @staticmethod
    def _finish(s, res, first_reply: str | None, turns: list, reply_rest: str | None) -> dict:
        reply = first_reply
        while res["type"] == "question":
            user = reply or NO_INFO
            turns.append({"question": res["question"], "asked_vars": res["ask"], "reply": user})
            res = s.reply(user)
            reply = reply_rest
        return {"answer": res.get("answer", ""), "insufficient_evidence": res.get("insufficient_evidence", False),
                "sources": res.get("sources", []), "trace": res.get("trace", ""), "turns": turns,
                "facts": res.get("facts", {}), "branches_shown": res.get("branches", []), "log": s.log}

    def runs(self, system: str, case: dict) -> list[dict]:
        """All runs of one system on one case: [{"name_suffix", "branch", "branch_source", "simulated_reply", ...}]."""
        query = case["query"]
        t0 = time.time()
        if system in ("llm_only", "rag"):
            import llm_only
            import rag
            res = llm_only.answer(self.llm, query) if system == "llm_only" else rag.answer(self.llm, self.retriever, query)
            return [{"suffix": "", "branch": None, "branch_source": None, "simulated_reply": None, "turns": [],
                     "facts": {}, "log": [], **res, "seconds": round(time.time() - t0, 1)}]
        import app
        if system == "no_ask":
            s = app.Session(self.llm, self.graph, self.retriever, ask=False)
            out = self._finish(s, s.start(query), None, [], None)
            return [{"suffix": "", "branch": None, "branch_source": None, "simulated_reply": None, **out,
                     "seconds": round(time.time() - t0, 1)}]
        # ours: the case's own branches if it has them ...
        case_branches = branches(case)
        if case_branches:
            runs = []
            for i, bkey in enumerate(case_branches):
                t1 = time.time()
                reply = SU.branch_reply(self.llm, case, bkey)          # natural sentence, cached
                s = app.Session(self.llm, self.graph, self.retriever, ask=True)
                # the branch fact is given at the first question; later questions get "as I said ... nothing else"
                out = self._finish(s, s.start(query), reply, [], f"As I said: {reply} Nothing else is known.")
                runs.append({"suffix": f"__b{i}", "branch": bkey, "branch_source": "case", "simulated_reply": reply,
                             **out, "seconds": round(time.time() - t1, 1)})
            return runs
        # ... otherwise every answer to the system's first question that changes the outcome (option a);
        # later questions get "I don't know", so the answer must cover what is still open
        s = app.Session(self.llm, self.graph, self.retriever, ask=True)
        first = s.start(query)
        if first["type"] != "question":
            out = self._finish(s, first, None, [], None)
            return [{"suffix": "", "branch": None, "branch_source": None, "simulated_reply": None, **out,
                     "seconds": round(time.time() - t0, 1)}]
        opts = [[(v, val) for _, val in s.options(v)] for v in first["ask"]]
        opts = [o for o in opts if o]
        combos = diverse(list(itertools.islice(itertools.product(*opts), 200)), MAX_GENERATED) if opts else []
        if not combos:
            out = self._finish(s, first, None, [], None)
            return [{"suffix": "", "branch": None, "branch_source": None, "simulated_reply": NO_INFO, **out,
                     "seconds": round(time.time() - t0, 1)}]
        runs = []
        t1 = time.time()
        out = self._finish(s.fork(), first, NO_INFO, [], None)      # the user cannot answer at all
        runs.append({"suffix": "__u", "branch": "unknown", "branch_source": "generated", "simulated_reply": NO_INFO,
                     **out, "seconds": round(time.time() - t1, 1)})
        for i, combo in enumerate(combos):
            t1 = time.time()
            reply = SU.reply_for(list(combo))
            out = self._finish(s.fork(), first, reply, [], None)
            runs.append({"suffix": f"__g{i}", "branch": "; ".join(f"{v}={val}" for v, val in combo),
                         "branch_source": "generated", "simulated_reply": reply, **out,
                         "seconds": round(time.time() - t1, 1)})
        return runs


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", choices=list(CASE_FILES), default="dev")
    ap.add_argument("--systems", nargs="+", choices=SYSTEMS, default=SYSTEMS)
    ap.add_argument("--ids", nargs="+", help="only these case ids")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--redo", action="store_true", help="re-run cases that already have a result file")
    ap.add_argument("--model", help="Ollama model (default: LLM_MODEL in .env, else qwen2.5:7b)")
    ap.add_argument("--num-ctx", type=int, default=8192)
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args()

    cases = json.loads(CASE_FILES[args.cases].read_text(encoding="utf-8"))["cases"]
    if args.ids:
        cases = [c for c in cases if c["case_id"] in args.ids]
    if args.limit:
        cases = cases[: args.limit]
    runner = Runner(args.model, args.num_ctx, args.timeout)
    out_root = ROOT / "results" / args.cases
    print(f"{len(cases)} cases x {args.systems} with {runner.llm.model} -> {out_root.relative_to(ROOT)}")

    for system in args.systems:
        (out_root / system).mkdir(parents=True, exist_ok=True)
        for case in cases:
            done = list((out_root / system).glob(f"{case['case_id']}.json")) + \
                list((out_root / system).glob(f"{case['case_id']}__*.json"))
            if done and not args.redo:
                continue
            for f in done:
                f.unlink()
            try:
                runs, status = runner.runs(system, case), "ok"
            except Exception as e:                       # noqa: BLE001 — record and continue
                runs = [{"suffix": "", "branch": None, "branch_source": None, "simulated_reply": None,
                         "error": f"{type(e).__name__}: {e}", "traceback": traceback.format_exc()}]
                status = "error"
            for r in runs:
                name = case["case_id"] + r.pop("suffix")
                rec = {"case_id": case["case_id"], "system": system, "model": runner.llm.model, "status": status,
                       "query": case["query"], **r}
                (out_root / system / f"{name}.json").write_text(
                    json.dumps(rec, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
                print(f"  {system:8s} {name:14s} {status:5s} {r.get('seconds', 0):6.1f}s  "
                      f"questions {len(r.get('turns', []))}" + (f"  [{r['branch']}]" if r.get("branch") else ""))
    print("Done. Next: python src/eval/score_answers.py --cases", args.cases)


if __name__ == "__main__":
    main()
