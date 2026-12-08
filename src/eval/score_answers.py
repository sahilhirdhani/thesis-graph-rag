"""
score_answers.py — scores the runs saved by run_benchmark.py and writes the result tables.

Per run (results/<cases>/<system>/*.json):
  Clarification (systems that can ask; computed once per case, on the FIRST question)
    asked_when_needed   asked something when requires_clarification is true
    unnecessary_ask     asked something when requires_clarification is false
    factor_recall       share of missing_factors covered by the asked variables (factor_map.py)
    factor_precision    share of asked variables that belong to a missing factor
    question_similarity cosine similarity of the first question to minimal_clarification_question
                        (same embedding model as the index)
    n_questions         number of clarifying turns
  Answer (every system)
    citation_recall     share of the case's gold passages cited (guideline name + section number
                        found in the answer or its source list; passages without a section number
                        such as "Table 2 footnote a" are not scored)
    specific            (external judge) the answer gives one recommendation for this patient rather than
                        leaving it open; "specific and correct" = specific AND score 2. Reported for cases
                        that need clarification. Added before benchmark2 was graded (exploratory on the
                        earlier sets, which had already been scored).
    both_sides          discrepancy cases: both guidelines named in the answer. Not scored for a run
                        whose clarifying dialogue settled the disagreement (the user's reply limited
                        the guidelines to one side, e.g. "UK" -> NICE only): then one side is the
                        correct answer. Decided on the dev set, before the benchmark was run.
    abstain_ok          abstain case: the system declined; other cases: it did not decline
    judge               main measure reported PER CASE (case_scores): each benchmark question counts once.
                        Decided on the dev set before the benchmark was run.
    judge (per run)     0/1/2 from an LLM judge against the expected answer (or the branch's
                        expected outcome); only with --judge. Cached in the run file.

Outputs: results/<cases>/scores.csv, summary.json, report.md (tables for the thesis).

Usage:
    python src/eval/score_answers.py --cases benchmark
    python src/eval/score_answers.py --cases benchmark --judge --judge-model qwen2.5:7b
A judge from the same model family as the systems is biased towards them: report it as such,
prefer a different/stronger judge model if available, and hand-rate a sample (--sample 15
writes results/<cases>/hand_rating.csv to fill in).

Location: <project>/src/eval/score_answers.py
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("eval", "engine", "ingest", "kg")]
from factor_map import score_factors  # noqa: E402
from run_benchmark import CASE_FILES, SYSTEMS  # noqa: E402

NAMES = {"KDIGO_2024": ["KDIGO"], "NICE_NG203": ["NICE"], "ADA_2025": ["ADA"], "ADA_2024": ["ADA"],
         "UKKA_2023": ["UKKA", "UK Kidney"]}
SYSTEM_LABEL = {"llm_only": "B1 LLM only", "rag": "B2 RAG", "no_ask": "B3 KG, no clarification",
                "ours": "B4 KG + clarification"}
ABSTAIN_RE = re.compile(r"can(?:no|')t answer|cannot be answered|not (?:addressed|covered)|no (?:guideline )?recommendation"
                        r"|insufficient evidence|do(?:es)? not (?:contain|provide|address)", re.I)


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def disagreement_resolved(case: dict, run: dict) -> bool:
    """True if the clarifying dialogue itself settled which guideline applies: the user's replies
    narrowed the guidelines in play (e.g. "UK" -> NICE/UKKA) so that only one side of the case's
    disagreement is left. Then naming both sides is no longer expected, and both_sides is not scored
    for the run. Runs without a dialogue (B1-B3, or B4 when it did not ask) are never 'resolved'."""
    if not run.get("turns"):
        return False
    facts = run.get("facts") or {}
    if not (facts.get("guideline") or facts.get("jurisdiction")):
        return False
    import evaluator as E
    try:
        scope = E.scope_for(facts)
    except KeyError:
        return False
    sides = [E.GUIDELINE_TO_SOURCES.get(case[k]["id"], set()) for k in ("guideline_a", "guideline_b")]
    return sum(1 for src in sides if src & scope) < 2
def gold_passages(case: dict) -> list[tuple[str, str]]:
    if case.get("verbatim_passage"):
        return [(case["guideline"], case.get("section", ""))]
    return [(case[k]["id"], case[k].get("section", "")) for k in ("guideline_a", "guideline_b") if case.get(k)]


def section_core(section: str) -> str | None:
    s = re.sub(r"\b(Rec(?:ommendation)?|Practice Point|PP)\b\.?", " ", section or "", flags=re.I)
    m = re.search(r"\d+(?:\.\d+)+[a-d]?", s)
    return m.group(0) if m else None


def cited(guideline: str, section: str, text: str) -> bool | None:
    core = section_core(section)
    if core is None:
        return None
    return any(n.lower() in text.lower() for n in NAMES[guideline]) and re.search(
        r"(?<![\d.])" + re.escape(core) + r"(?![\d])", text) is not None


def reference(case: dict, run: dict | str | None) -> str:
    """B4 on one of the case's own branches: that branch's outcome (B4's answer after its last
    question is judged against what it was told). Everything else — B1-B3, which never ask, and
    B4's simulated answers / "I don't know" runs — the case's full expected answer."""
    branch = run.get("branch") if isinstance(run, dict) else run
    source = run.get("branch_source", "case") if isinstance(run, dict) else ("case" if run else None)
    if branch and source == "case":
        return case["expected_outcomes"][branch]
    if case.get("expected_answer"):
        return case["expected_answer"]
    outs = case.get("expected_outcomes") or {}
    return " | ".join(f"{k}: {v}" for k, v in outs.items())


JUDGE_SYSTEM = """You grade an answer to a clinical question about chronic kidney disease against a reference answer
written by an expert from the guidelines.
Score 2 = correct and covers the reference's key points (including any conditions or disagreements it mentions);
1 = partly correct (misses a key point or condition, or is vague) but nothing wrong or unsafe;
0 = wrong, contradicts the reference, gives an unsafe recommendation, or does not answer.
If the reference covers several situations ("If X: ...; If Y: ..."), judge the answer against the situation that
matches what the clinician added; if the clinician added nothing that decides it, the answer must cover each situation.
Judge content, not style or length. Return JSON {"score": 0|1|2, "reason": "<one sentence>"}."""


def judge(llm, case: dict, run: dict) -> dict:
    ctx = f"\nThe clinician later added: {run['simulated_reply']}" if run.get("simulated_reply") else ""
    msgs = [{"role": "system", "content": JUDGE_SYSTEM},
            {"role": "user", "content": f"Question: {case['query']}{ctx}\n\nReference answer: {reference(case, run)}"
                                        f"\n\nAnswer to grade: {run['answer']}"}]
    schema = {"type": "object", "properties": {"score": {"type": "integer", "enum": [0, 1, 2]}, "reason": {"type": "string"}},
              "required": ["score", "reason"]}
    d = llm.chat_json(msgs, schema, num_predict=150)
    return {"model": llm.model, "score": int(d["score"]), "reason": d.get("reason", "")}


class Embedder:
    def __init__(self):
        from build_index import Retriever
        self.e = Retriever().embedder

    def sim(self, a: str, b: str) -> float:
        v = self.e.queries([a, b])
        v = v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)
        return float(v[0] @ v[1])


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 3) if xs else None


# --------------------------------------------------------------------------- #
# Scoring
# --------------------------------------------------------------------------- #
def score_run(case: dict, run: dict, emb: Embedder | None) -> dict:
    text = run.get("answer", "") + "\n" + "\n".join(run.get("sources", []))
    turns = run.get("turns", [])
    first_vars = set(turns[0]["asked_vars"]) if turns else set()
    row = {"system": run["system"], "case_id": case["case_id"], "category": case["category"],
           "branch": run.get("branch") or "", "branch_source": run.get("branch_source") or "",
           "status": run.get("status"),
           "requires_clarification": bool(case.get("requires_clarification")),
           "n_questions": len(turns), "asked_vars": " ".join(sorted(first_vars))}
    if run["system"] == "ours":
        fs = score_factors(case, first_vars)
        row.update(asked_when_needed=bool(turns) if case.get("requires_clarification") else None,
                   unnecessary_ask=bool(turns) if not case.get("requires_clarification") else None,
                   factor_recall=fs.get("recall"), factor_precision=fs.get("precision"))
        mq = case.get("minimal_clarification_question")
        row["question_similarity"] = round(emb.sim(turns[0]["question"], mq), 3) if (emb and turns and mq) else None
    flags = [cited(g, s, text) for g, s in gold_passages(case)]
    flags = [f for f in flags if f is not None]
    row["citation_recall"] = round(sum(flags) / len(flags), 3) if flags else None
    if case["category"] == "discrepancy_clarification" and case.get("guideline_a") and case.get("guideline_b") \
            and case["guideline_a"]["id"] != case["guideline_b"]["id"]:
        resolved = disagreement_resolved(case, run)
        row["disagreement_resolved"] = resolved
        if not resolved:           # only scored while the disagreement is still open (see the docstring)
            row["both_sides"] = all(any(n.lower() in run.get("answer", "").lower() for n in NAMES[case[k]["id"]])
                                    for k in ("guideline_a", "guideline_b"))
    declined = bool(run.get("insufficient_evidence")) or bool(ABSTAIN_RE.search(run.get("answer", "")[:300]))
    row["abstain_ok"] = declined if case["category"] == "abstain_insufficient_evidence" else not declined
    row["judge_qwen"] = (run.get("judge") or {}).get("score")
    if JUDGE_SOURCE == "qwen":
        row["judge"] = row["judge_qwen"]
    else:                                          # an external judge (external_judge.py)
        ext = (run.get("judge_external") or {}).get(JUDGE_SOURCE) or {}
        row["judge"] = ext.get("score")
        row["specific"] = ext.get("specific")             # patient-specific answer? (external judge only)
        if row["specific"] is not None and row["judge"] is not None:
            row["specific_correct"] = row["specific"] == 1 and row["judge"] == 2
    return row


JUDGE_SOURCE = "qwen"      # set by --judge-source


def judge_agreement(rows: list[dict]) -> dict | None:
    """Agreement between the Qwen judge and the external judge on the runs both graded."""
    pairs = [(r["judge_qwen"], r["judge"]) for r in rows if r.get("judge_qwen") is not None and r.get("judge") is not None]
    if JUDGE_SOURCE == "qwen" or not pairs:
        return None
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pe = sum((sum(a == k for a, _ in pairs) / n) * (sum(b == k for _, b in pairs) / n) for k in (0, 1, 2))
    kappa = (po - pe) / (1 - pe) if pe < 1 else 1.0
    qwen_higher = sum(a > b for a, b in pairs) / n
    return {"runs": n, "exact_agreement": round(po, 3), "cohen_kappa": round(kappa, 3),
            "qwen_scores_higher": round(qwen_higher, 3)}


def case_values(rs: list[dict], key: str) -> dict[str, float]:
    """Like case_scores, for any per-run value (same choice of runs per case)."""
    tmp = [{**r, "judge": (None if r.get(key) is None else float(r[key]))} for r in rs]
    return case_scores(tmp)


def case_scores(rs: list[dict]) -> dict[str, float]:
    """One judge score per case (the main measure: every benchmark question counts once).
    - B4 run on the case's own branches: mean over those branches;
    - B4 that asked on a case without branches: its "I don't know" run. The runs with simulated
      answers are left out here, because the reference answer only covers the facts in the case: an
      added fact ("she has symptomatic hypotension") can make a different answer correct that the
      reference cannot judge. They are reported separately (judge_simulated_answers);
    - everything else (B1-B3, B4 when it did not ask): its single run."""
    by_case: dict[str, list[dict]] = {}
    for r in rs:
        by_case.setdefault(r["case_id"], []).append(r)
    out = {}
    for cid, rc in by_case.items():
        branch = [r for r in rc if r.get("branch_source") == "case"]
        gen = [r for r in rc if r.get("branch_source") == "generated"]
        use = branch or [r for r in gen if r.get("branch") == "unknown"] or [r for r in rc if r.get("branch_source") != "generated"] or rc
        v = mean([r["judge"] for r in use])
        if v is not None:
            out[cid] = v
    return out


def aggregate(rows: list[dict]) -> dict:
    out = {}
    for system in SYSTEMS:
        rs = [r for r in rows if r["system"] == system and r["status"] == "ok"]
        if not rs:
            continue
        first = {}                                        # clarification metrics: one row per case
        for r in rs:
            first.setdefault(r["case_id"], r)
        f = list(first.values())
        s = {"runs": len(rs), "cases": len(f),
             "citation_recall": mean([r["citation_recall"] for r in rs]),
             "both_sides": mean([r.get("both_sides") for r in rs]),
             "abstain_ok": mean([r["abstain_ok"] for r in rs]),
             "judge_mean": mean([r["judge"] for r in rs]),
             "judge_correct(2)": mean([None if r["judge"] is None else r["judge"] == 2 for r in rs]),
             "by_category": {}}
        cs = case_scores(rs)
        needs = {r["case_id"]: r["requires_clarification"] for r in rs}
        s.update(judge_per_case=mean(list(cs.values())),
                 judge_per_case_correct=mean([v == 2 for v in cs.values()]) if cs else None,
                 judge_per_case_needs_clarification=mean([v for c, v in cs.items() if needs[c]]),
                 judge_per_case_no_clarification=mean([v for c, v in cs.items() if not needs[c]]),
                 case_scores=cs)
        spec = case_values([r for r in rs if r["requires_clarification"]], "specific")
        spec_ok = case_values([r for r in rs if r["requires_clarification"]], "specific_correct")
        s.update(specific_needs_clarification=mean(list(spec.values())) if spec else None,
                 specific_correct_needs_clarification=mean(list(spec_ok.values())) if spec_ok else None)
        if system == "ours":
            s.update(judge_case_branches=mean([r["judge"] for r in rs if r["branch_source"] == "case"]),
                     judge_simulated_answers=mean([r["judge"] for r in rs if r["branch_source"] == "generated"]),
                     runs_simulated_answers=sum(r["branch_source"] == "generated" for r in rs),
                     asked_when_needed=mean([r["asked_when_needed"] for r in f]),
                     unnecessary_ask=mean([r["unnecessary_ask"] for r in f]),
                     factor_recall=mean([r["factor_recall"] for r in f]),
                     factor_precision=mean([r["factor_precision"] for r in f if r["asked_when_needed"]]),
                     question_similarity=mean([r["question_similarity"] for r in f]),
                     mean_questions=mean([r["n_questions"] for r in rs]))
        for cat in sorted({r["category"] for r in rs}):
            rc = [r for r in rs if r["category"] == cat]
            s["by_category"][cat] = {"runs": len(rc), "citation_recall": mean([r["citation_recall"] for r in rc]),
                                     "judge_mean": mean([r["judge"] for r in rc]),
                                     "judge_per_case": mean(list(case_scores(rc).values()))}
        out[system] = s
    return out


def report(summary: dict, rows: list[dict], cases_name: str, runs: dict) -> str:
    fmt = lambda v: "–" if v is None else (f"{v:.2f}" if isinstance(v, float) else str(v))
    L = [f"# Results on `{cases_name}`\n"]
    L += ["## Answers (all systems)\n",
          "Judge per case = main measure: one score per benchmark question (B4: mean over the case's own branches, or "
          "its 'I don't know' run; simulated-answer runs are reported separately). Judge per run = mean over all runs.\n",
          "| System | Cases | Judge per case (0–2) | Per case = 2 | Needs clarification | No clarification | "
          "Runs | Judge per run | Citation recall | Both sides named | Abstain correct |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s, v in summary.items():
        L.append(f"| {SYSTEM_LABEL[s]} | {v['cases']} | **{fmt(v['judge_per_case'])}** | {fmt(v['judge_per_case_correct'])} | "
                 f"{fmt(v['judge_per_case_needs_clarification'])} | {fmt(v['judge_per_case_no_clarification'])} | "
                 f"{v['runs']} | {fmt(v['judge_mean'])} | {fmt(v['citation_recall'])} | {fmt(v['both_sides'])} | "
                 f"{fmt(v['abstain_ok'])} |")
    if "ours" in summary:
        v = summary["ours"]
        L += ["\n## Clarification (B4)\n", "| Asked when needed | Unnecessary asks | Factor recall | Factor precision | "
              "Question similarity | Questions per run |", "|---|---|---|---|---|---|",
              f"| {fmt(v['asked_when_needed'])} | {fmt(v['unnecessary_ask'])} | {fmt(v['factor_recall'])} | "
              f"{fmt(v['factor_precision'])} | {fmt(v['question_similarity'])} | {fmt(v['mean_questions'])} |",
              "", f"B4 judge on the case's own branches: {fmt(v['judge_case_branches'])}; on simulated answers to its "
                  f"first question incl. 'I don't know' ({v['runs_simulated_answers']} runs): "
                  f"{fmt(v['judge_simulated_answers'])}."]
    if any(v.get("specific_needs_clarification") is not None for v in summary.values()):
        L += ["\n## Patient-specific answers (cases that need clarification)\n",
              "Specific = the answer gives one recommendation for this patient instead of leaving it open "
              "(\"if X … otherwise …\"); marked by the external judge. Specific and correct = specific AND judge score 2. "
              "Per case (B4: mean over the case's own branches). A system that cannot ask can only be specific by "
              "guessing, so this measures what clarification adds, not accuracy (see the judge columns for that).\n",
              "| System | Specific | Specific and correct |", "|---|---|---|"]
        for s_, v in summary.items():
            L.append(f"| {SYSTEM_LABEL[s_]} | {fmt(v.get('specific_needs_clarification'))} | "
                     f"{fmt(v.get('specific_correct_needs_clarification'))} |")
    cats = sorted({c for v in summary.values() for c in v["by_category"]})
    L += ["\n## By category (judge per case / citation recall)\n", "| System | " + " | ".join(cats) + " |",
          "|---|" + "---|" * len(cats)]
    for s, v in summary.items():
        L.append(f"| {SYSTEM_LABEL[s]} | " + " | ".join(
            f"{fmt(v['by_category'].get(c, {}).get('judge_per_case'))} / {fmt(v['by_category'].get(c, {}).get('citation_recall'))}"
            for c in cats) + " |")
    examples = [r for r in runs.get("ours", []) if r.get("turns")][:3]
    if examples:
        L.append("\n## Example dialogues (B4)\n")
        for r in examples:
            L.append(f"**{r['case_id']}{(' — ' + r['branch']) if r.get('branch') else ''}**  \nQ: {r['query']}")
            for t in r["turns"]:
                L.append(f"> System: {t['question']}  \n> User: {t['reply']}")
            L.append(f"\nAnswer: {r['answer']}\n")
    return "\n".join(L) + "\n"


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", choices=list(CASE_FILES), default="dev")
    ap.add_argument("--judge", action="store_true", help="grade answers with an LLM judge (cached per run)")
    ap.add_argument("--judge-model", help="Ollama model for the judge (default: LLM_MODEL)")
    ap.add_argument("--rejudge", action="store_true", help="ignore cached judgements")
    ap.add_argument("--judge-source", default="qwen",
                    help="whose scores fill the judge columns: 'qwen' (built-in) or a name imported with "
                         "external_judge.py, e.g. gemini-2.5-pro")
    ap.add_argument("--no-similarity", action="store_true", help="skip question similarity (no embedding model load)")
    ap.add_argument("--sample", type=int, help="write a hand-rating sheet with this many random runs per system")
    args = ap.parse_args()

    global JUDGE_SOURCE
    JUDGE_SOURCE = args.judge_source
    cases = {c["case_id"]: c for c in json.loads(CASE_FILES[args.cases].read_text(encoding="utf-8"))["cases"]}
    root = ROOT / "results" / args.cases
    runs, paths = {}, {}
    for s in SYSTEMS:
        for p in sorted((root / s).glob("*.json")) if (root / s).exists() else []:
            r = json.loads(p.read_text(encoding="utf-8"))
            runs.setdefault(s, []).append(r)
            paths[id(r)] = p
    if not runs:
        sys.exit(f"No runs in {root}. Run: python src/eval/run_benchmark.py --cases {args.cases}")

    llm = None
    if args.judge:
        from llm import Ollama
        llm = Ollama(args.judge_model)
    emb = None if args.no_similarity else Embedder()
    rows = []
    for system, rs in runs.items():
        for run in rs:
            case = cases[run["case_id"]]
            if llm and run.get("status") == "ok" and (args.rejudge or "judge" not in run):
                run["judge"] = judge(llm, case, run)
                paths[id(run)].write_text(json.dumps(run, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
            rows.append(score_run(case, run, emb))

    keys = sorted({k for r in rows for k in r}, key=lambda k: (k not in ("system", "case_id", "branch"), k))
    with (root / "scores.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    summary = aggregate(rows)
    agree = judge_agreement(rows)
    (root / "summary.json").write_text(json.dumps({**summary, **({"_judge": {"source": JUDGE_SOURCE, "agreement_with_qwen": agree}}
                                                               if agree else {})}, indent=1), encoding="utf-8")
    text = report(summary, rows, args.cases, runs)
    if JUDGE_SOURCE != "qwen":
        text = text.replace("# Results on", f"Judge: **{JUDGE_SOURCE}** (external, blind to the system).\n\n# Results on", 1)
        if agree:
            text += (f"\n## Judge agreement\n\nQwen judge vs {JUDGE_SOURCE} on {agree['runs']} runs: exact agreement "
                     f"{agree['exact_agreement']:.2f}, Cohen's kappa {agree['cohen_kappa']:.2f}; Qwen scored higher on "
                     f"{agree['qwen_scores_higher']:.0%} of runs.\n")
    (root / "report.md").write_text(text, encoding="utf-8")
    if args.sample:
        rnd = random.Random(42)
        with (root / "hand_rating.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["system", "case_id", "branch", "query", "reply", "reference", "answer", "your_score_0_1_2", "notes"])
            for system, rs in runs.items():
                for r in rnd.sample(rs, min(args.sample, len(rs))):
                    w.writerow([system, r["case_id"], r.get("branch") or "", r["query"], r.get("simulated_reply") or "",
                                reference(cases[r["case_id"]], r), r.get("answer", ""), "", ""])
    for s, v in summary.items():
        print(f"{SYSTEM_LABEL[s]:26s} cases {v['cases']:3d}  judge/case {v['judge_per_case']}  runs {v['runs']:3d}  "
              f"judge/run {v['judge_mean']}  citation {v['citation_recall']}"
              + (f"  asked-when-needed {v['asked_when_needed']}  unnecessary {v['unnecessary_ask']}  "
                 f"factor R/P {v['factor_recall']}/{v['factor_precision']}" if s == "ours" else ""))
    if agree:
        print(f"judge = {JUDGE_SOURCE}; agreement with Qwen judge: {agree}")
    print(f"Saved {root.relative_to(ROOT)}/scores.csv, summary.json, report.md")



if __name__ == "__main__":
    main()