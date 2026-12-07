"""
run_benchmark.py — runs the systems on a case file and saves every dialogue.

Systems
    llm_only   B1  LLM alone                                   (src/baselines/llm_only.py)
    rag        B2  retrieve top-k passages + LLM                (src/baselines/rag.py)
    no_ask     B3  knowledge graph, answers without asking      (src/engine/app.py, ask=False)
    ours       B4  knowledge graph + clarifying questions       (src/engine/app.py)

What each system receives: ONLY the case's `query`. Nothing else from the case file
reaches a system. When a system asks a question, a simulated user replies:
  * cases with several `expected_outcomes` branches ("If pregnant ...", "If not ...") are run
    once per branch; the simulated user states that branch's condition as the reply
    ("If metabolically unstable or frail" -> "The patient is metabolically unstable or frail.").
    The answer is later judged against that branch's expected outcome.
  * any other case: the simulated user has no further information ("I don't know.").
This keeps the user's side fixed and identical for every system.

Results: results/<cases>/<system>/<case_id>[__b<n>].json — one file per run. Runs are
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
import json
import re
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("engine", "baselines", "ingest", "kg")]

CASE_FILES = {"benchmark": ROOT / "data" / "benchmark_48.json", "dev": ROOT / "data" / "dev" / "dev_cases.json"}
SYSTEMS = ["llm_only", "rag", "no_ask", "ours"]
NO_INFO = "I don't know; no further information is available."


# --------------------------------------------------------------------------- #
# Simulated user
# --------------------------------------------------------------------------- #
def branches(case: dict) -> list[tuple[str | None, str | None]]:
    """[(branch_key, reply_text)] — one run per branch; (None, None) if the case has no branches."""
    outs = case.get("expected_outcomes") or {}
    keys = [k for k in outs if re.match(r"^\s*if\b", k, re.I)]
    if case.get("requires_clarification") and len(keys) >= 2:
        return [(k, condition_reply(k)) for k in keys]
    return [(None, None)]


def condition_reply(key: str) -> str:
    cond = re.sub(r"^\s*if\s+", "", key, flags=re.I).strip().rstrip(":.")
    cond = re.sub(r"^(the )?patient (is|has)\s+", "", cond, flags=re.I)
    if re.match(r"^(is|are|has|have|was|does|did|not|no|on|taking|already|eGFR|uACR|ACR|HbA1c|K|serum)\b", cond, re.I) \
            or re.search(r"[<>≥≤=]|\d", cond):
        return f"Regarding the patient: {cond}."
    return f"The patient is {cond}."


# --------------------------------------------------------------------------- #
# Running one case
# --------------------------------------------------------------------------- #
class Runner:
    def __init__(self, model: str | None, num_ctx: int, timeout: int):
        from llm import Ollama # type:ignore
        self.llm = Ollama(model, num_ctx=num_ctx, timeout=timeout)
        self._graph = self._retriever = None

    @property
    def graph(self):
        if self._graph is None:
            import evaluator as E # type:ignore
            self._graph = E.Graph()
        return self._graph

    @property
    def retriever(self):
        if self._retriever is None:
            from build_index import Retriever # type:ignore
            self._retriever = Retriever()
        return self._retriever

    def run(self, system: str, case: dict, reply: str | None) -> dict:
        query = case["query"]
        t0 = time.time()
        if system == "llm_only":
            import llm_only # type:ignore
            res, turns, log = llm_only.answer(self.llm, query), [], []
        elif system == "rag":
            import rag # type:ignore
            res, turns, log = rag.answer(self.llm, self.retriever, query), [], []
        else:
            import app # type:ignore
            s = app.Session(self.llm, self.graph, self.retriever, ask=(system == "ours"))
            res, turns = s.start(query), []
            while res["type"] == "question":
                user = reply or NO_INFO
                turns.append({"question": res["question"], "asked_vars": res["ask"], "reply": user})
                res = s.reply(user)
            log = s.log
        return {"answer": res.get("answer", ""), "insufficient_evidence": res.get("insufficient_evidence", False),
                "sources": res.get("sources", []), "trace": res.get("trace", ""), "turns": turns,
                "facts": res.get("facts", {}), "log": log, "seconds": round(time.time() - t0, 1)}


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
            for bi, (bkey, reply) in enumerate(branches(case)):
                name = case["case_id"] + (f"__b{bi}" if bkey else "")
                path = out_root / system / f"{name}.json"
                if path.exists() and not args.redo:
                    continue
                try:
                    res = runner.run(system, case, reply)
                    status = "ok"
                except Exception as e:                       # noqa: BLE001 — record and continue
                    res, status = {"error": f"{type(e).__name__}: {e}", "traceback": traceback.format_exc()}, "error"
                rec = {"case_id": case["case_id"], "branch": bkey, "simulated_reply": reply, "system": system,
                       "model": runner.llm.model, "status": status, "query": case["query"], **res}
                path.write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
                q = len(res.get("turns", []))
                print(f"  {system:8s} {name:14s} {status:5s} {res.get('seconds', 0):6.1f}s  questions {q}")
    print("Done. Next: python src/eval/score_answers.py --cases", args.cases)


if __name__ == "__main__":
    main()