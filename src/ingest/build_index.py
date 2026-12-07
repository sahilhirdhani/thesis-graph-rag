"""
build_index.py — File 6 of the CKD GraphRAG pipeline.

Builds the embedding index used to find the starting points of a query in the
knowledge graph: every recommendation and every rationale chunk is embedded once.

The embedding model is chosen ONCE by a retrieval comparison on the DEVELOPMENT
cases (data/dev/dev_cases.json; bge-small vs PubMedBERT-embeddings vs MedCPT) — never
on the benchmark, which is the test set. Benchmark retrieval scores can be reported
afterwards with --eval-benchmark. The comparison result is cached; later runs reuse the
chosen model and only rebuild the index when the corpus or the model changes.

Everything is stored in <project>/data/index/:
    model_comparison.json / .md   comparison results (written once; reused afterwards)
    config.json                   chosen model, similarity type, corpus fingerprint
    embeddings.npy                one row per item (float32)
    items.jsonl                   the item behind each row (id, kind, source, page, rec_ids, text)

Usage (from the project root):
    python src/ingest/build_index.py                 # first run: compare once, then build; later: no-op if up to date
    python src/ingest/build_index.py --compare       # force the comparison to run again
    python src/ingest/build_index.py --model medcpt  # build with a given model (bge-small | pubmedbert | medcpt)
    python src/ingest/build_index.py --rebuild       # rebuild the index even if up to date
    python src/ingest/build_index.py --query "SGLT2i at eGFR 18?" -k 5   # try a search

Needs: pip install sentence-transformers transformers torch numpy
Models download from Hugging Face on first use (~130 MB to ~440 MB each).
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PROC = ROOT / "data" / "processed"
INDEX = ROOT / "data" / "index"
BENCHMARK = ROOT / "data" / "benchmark_48.json"      # test set: only reported (--eval-benchmark), never used to choose
DEV = ROOT / "data" / "dev" / "dev_cases.json"        # development set: used to choose the embedding model

MODELS = {
    "bge-small":  {"kind": "st", "name": "BAAI/bge-small-en-v1.5",
                   "query_prefix": "Represent this sentence for searching relevant passages: "},
    "pubmedbert": {"kind": "st", "name": "NeuML/pubmedbert-base-embeddings", "query_prefix": ""},
    "medcpt":     {"kind": "medcpt", "name": "ncbi/MedCPT-Query-Encoder + ncbi/MedCPT-Article-Encoder"},
}
SOURCE_NAMES = {"kdigo_2024": "KDIGO 2024", "ada_2024": "ADA 2024", "ada_2025": "ADA 2025",
                "nice_ng203": "NICE NG203", "ukka_2023": "UKKA 2023"}
BENCH_SOURCES = {"KDIGO_2024": "kdigo_2024", "NICE_NG203": "nice_ng203", "ADA_2025": "ada_2025",
                 "ADA_2024": "ada_2024", "UKKA_2023": "ukka_2023"}


# --------------------------------------------------------------------------- #
# Corpus
# --------------------------------------------------------------------------- #
def load_items() -> list[dict]:
    """Recommendations + rationale chunks, each with a title (source + location) and text."""
    for f in ("recommendations.jsonl", "rationale_chunks.jsonl"):
        if not (PROC / f).exists():
            sys.exit(f"Missing data/processed/{f}. Run ingest.py and chunk_rationale.py first.")
    items = []
    for line in (PROC / "recommendations.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        items.append({"id": r["id"], "kind": "rec", "source": r["source"], "page": r["page"],
                      "rec_ids": [r["id"]],
                      "title": f"{SOURCE_NAMES[r['source']]} {r['local_id']} | {r['section']}",
                      "text": r["text"]})
    for line in (PROC / "rationale_chunks.jsonl").read_text(encoding="utf-8").splitlines():
        c = json.loads(line)
        items.append({"id": c["chunk_id"], "kind": "chunk", "source": c["source"], "page": c["page"],
                      "rec_ids": c["rec_ids"], "link_method": c["link_method"],
                      "title": f"{SOURCE_NAMES[c['source']]} | {c['heading']}", "text": c["text"]})
    return items


def fingerprint(items: list[dict], model_key: str) -> str:
    h = hashlib.sha256(model_key.encode())
    for it in items:
        h.update(it["id"].encode())
        h.update(it["title"].encode())
        h.update(it["text"].encode())
    return h.hexdigest()[:16]


# --------------------------------------------------------------------------- #
# Embedders
# --------------------------------------------------------------------------- #
class STEmbedder:
    """sentence-transformers model; vectors are L2-normalised, similarity = cosine."""
    similarity = "cosine"

    def __init__(self, key: str):
        from sentence_transformers import SentenceTransformer
        self.cfg = MODELS[key]
        self.model = SentenceTransformer(self.cfg["name"])

    def docs(self, items: list[dict]) -> np.ndarray:
        texts = [f"{it['title']}. {it['text']}" for it in items]
        return self.model.encode(texts, batch_size=32, normalize_embeddings=True,
                                 show_progress_bar=True, convert_to_numpy=True).astype(np.float32)

    def queries(self, qs: list[str]) -> np.ndarray:
        return self.model.encode([self.cfg["query_prefix"] + q for q in qs], batch_size=32,
                                 normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)


class MedCPTEmbedder:
    """MedCPT: separate query and article encoders (CLS vectors), similarity = dot product,
    as in the model card (articles are encoded as [title, text] pairs)."""
    similarity = "dot"

    def __init__(self, key: str = "medcpt"):
        import torch
        from transformers import AutoModel, AutoTokenizer
        self.torch = torch
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.q_tok = AutoTokenizer.from_pretrained("ncbi/MedCPT-Query-Encoder")
        self.q_enc = AutoModel.from_pretrained("ncbi/MedCPT-Query-Encoder").to(self.device).eval()
        self.a_tok = AutoTokenizer.from_pretrained("ncbi/MedCPT-Article-Encoder")
        self.a_enc = AutoModel.from_pretrained("ncbi/MedCPT-Article-Encoder").to(self.device).eval()

    def _run(self, tok, enc, batch, max_len) -> np.ndarray:
        with self.torch.no_grad():
            x = tok(batch, truncation=True, padding=True, return_tensors="pt", max_length=max_len).to(self.device)
            return enc(**x).last_hidden_state[:, 0, :].cpu().numpy().astype(np.float32)

    def docs(self, items: list[dict]) -> np.ndarray:
        out = []
        for i in range(0, len(items), 16):
            pairs = [[it["title"], it["text"]] for it in items[i:i + 16]]
            out.append(self._run(self.a_tok, self.a_enc, pairs, 512))
            print(f"\r  MedCPT articles {min(i + 16, len(items))}/{len(items)}", end="", flush=True)
        print()
        return np.vstack(out)

    def queries(self, qs: list[str]) -> np.ndarray:
        return np.vstack([self._run(self.q_tok, self.q_enc, qs[i:i + 32], 64) for i in range(0, len(qs), 32)])


class FakeEmbedder:
    """Hashed bag-of-words vectors for testing this script without downloading models."""
    similarity = "cosine"

    def __init__(self, key: str = "fake", dim: int = 512):
        self.dim = dim

    def _vec(self, text: str) -> np.ndarray:
        v = np.zeros(self.dim, dtype=np.float32)
        for w in re.findall(r"[a-z0-9]+", text.lower()):
            v[int(hashlib.md5(w.encode()).hexdigest(), 16) % self.dim] += 1
        return v / (np.linalg.norm(v) or 1)

    def docs(self, items):
        return np.vstack([self._vec(it["title"] + " " + it["text"]) for it in items])

    def queries(self, qs):
        return np.vstack([self._vec(q) for q in qs])


def make_embedder(key: str):
    if key == "fake":
        return FakeEmbedder()
    try:
        return MedCPTEmbedder() if MODELS[key]["kind"] == "medcpt" else STEmbedder(key)
    except ImportError:
        sys.exit("pip install sentence-transformers transformers torch numpy")


# --------------------------------------------------------------------------- #
# Retrieval (also used by the engine at query time)
# --------------------------------------------------------------------------- #
class Retriever:
    """Loads data/index and searches it. The query model is loaded lazily."""

    def __init__(self, index_dir: Path = INDEX):
        cfg_path = index_dir / "config.json"
        if not cfg_path.exists():
            raise FileNotFoundError("No index yet. Run: python src/ingest/build_index.py")
        self.cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        self.emb = np.load(index_dir / "embeddings.npy")
        self.items = [json.loads(line) for line in (index_dir / "items.jsonl").read_text(encoding="utf-8").splitlines()]
        self._embedder = None

    @property
    def embedder(self):
        if self._embedder is None:
            self._embedder = make_embedder(self.cfg["model_key"])
        return self._embedder

    def search(self, query: str, k: int = 10, sources: list[str] | None = None) -> list[dict]:
        q = self.embedder.queries([query])[0]
        scores = self.emb @ q
        order = np.argsort(-scores)
        hits = []
        for i in order:
            it = self.items[i]
            if sources and it["source"] not in sources:
                continue
            hits.append({**it, "score": float(scores[i])})
            if len(hits) == k:
                break
        return hits


# --------------------------------------------------------------------------- #
# Gold relevance from the benchmark (for the model comparison)
# --------------------------------------------------------------------------- #
def _simple(s: str) -> str:
    s = s.lower().replace("m²", "m2").replace(">=", "").replace("<=", "").replace("≥", "").replace("≤", "")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def gold_relevance(items: list[dict], path: Path = DEV) -> list[dict]:
    """For each case in `path` (dev or benchmark format), find the item(s) containing each verbatim passage.
    A case's 'needs' = one entry per passage; a retrieved item satisfies a need if it is
    the passage's item, or a recommendation/chunk directly linked to it."""
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    by_source: dict[str, list[tuple[str, dict]]] = {}
    for it in items:
        by_source.setdefault(it["source"], []).append((_simple(it["text"]), it))
    out = []
    for c in cases:
        passages = ([(c["guideline"], c["verbatim_passage"])] if "guideline" in c else
                    [(c[k]["id"], c[k]["verbatim_passage"]) for k in ("guideline_a", "guideline_b") if c.get(k)])
        needs = []
        for g, text in passages:
            for piece in re.split(r"\s*\.\.\.\s*", text):
                p = _simple(re.sub(r"^(Recommendation|Practice Point) [\d.]+:|^\d+\.\d+[a-d]?\s|^1\.\d+\.\d+\s", "", piece))
                p = re.sub(r"^a excludes", "excludes", p)[:160]
                if len(p) < 30:
                    continue
                scored = []
                for t, it in by_source[BENCH_SOURCES[g]]:
                    m = difflib.SequenceMatcher(None, p, t, autojunk=False).find_longest_match(0, len(p), 0, len(t))
                    scored.append((m.size / len(p), it))
                best = max(s for s, _ in scored)
                if best >= 0.5:
                    ok: set = set()
                    for s, it in scored:                      # several items can hold identical text
                        if s >= best - 0.01:
                            ok |= {it["id"]} | set(it["rec_ids"] if it["kind"] == "chunk" else [])
                    if ok not in needs:                       # a passage split at "..." counts once
                        needs.append(ok)
        if needs:
            out.append({"case_id": c["case_id"], "query": c["query"], "needs": needs})
    return out


def evaluate(emb_items: np.ndarray, embedder, items: list[dict], gold: list[dict], ks=(5, 10)) -> dict:
    """Recall@k = share of a case's needed passages found in the top k (averaged over cases);
    MRR@10 = 1 / rank of the first useful item."""
    Q = embedder.queries([g["query"] for g in gold])
    scores = Q @ emb_items.T
    res = {f"recall@{k}": 0.0 for k in ks} | {"mrr@10": 0.0}
    per_case = {}
    for qi, g in enumerate(gold):
        ranked = np.argsort(-scores[qi])[: max(ks)]

        def useful(i: int, need: set) -> bool:
            it = items[i]
            return it["id"] in need or (it["kind"] == "chunk" and it.get("link_method") in ("anchored", "box")
                                        and bool(set(it["rec_ids"]) & need))
        for k in ks:
            found = sum(any(useful(i, need) for i in ranked[:k]) for need in g["needs"])
            res[f"recall@{k}"] += found / len(g["needs"])
        first = next((r for r, i in enumerate(ranked[:10], 1) if any(useful(i, n) for n in g["needs"])), None)
        res["mrr@10"] += 1 / first if first else 0
        per_case[g["case_id"]] = first
    n = len(gold)
    return {k: round(v / n, 3) for k, v in res.items()} | {"cases": n, "first_hit_rank": per_case}


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def compare(items: list[dict], keys: list[str]) -> dict:
    gold = gold_relevance(items, DEV)
    print(f"Comparing {keys} on {len(gold)} development queries "
          f"({sum(len(g['needs']) for g in gold)} gold passages)")
    results = {}
    for key in keys:
        print(f"\n[{key}] {MODELS.get(key, {'name': key})['name']}")
        t0 = time.time()
        emb = make_embedder(key)
        vecs = emb.docs(items)
        r = evaluate(vecs, emb, items, gold)
        r["seconds"] = round(time.time() - t0, 1)
        results[key] = r
        print(f"  recall@5 {r['recall@5']:.3f}  recall@10 {r['recall@10']:.3f}  MRR@10 {r['mrr@10']:.3f}  ({r['seconds']}s)")
        del emb
    best = max(results, key=lambda k: (results[k]["recall@10"], results[k]["mrr@10"]))
    report = {"date": time.strftime("%Y-%m-%d %H:%M"), "n_items": len(items), "n_queries": len(gold),
              "selection_set": "data/dev/dev_cases.json (development set; the benchmark is not used for selection)",
              "selection_rule": "highest recall@10, ties broken by MRR@10", "selected": best, "results": results}
    INDEX.mkdir(parents=True, exist_ok=True)
    (INDEX / "model_comparison.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    md = ["| Model | Recall@5 | Recall@10 | MRR@10 | Time (s) |", "|---|---|---|---|---|"]
    for k, r in results.items():
        md.append(f"| {MODELS.get(k, {'name': k})['name']}{' **(selected)**' if k == best else ''} | "
                  f"{r['recall@5']:.3f} | {r['recall@10']:.3f} | {r['mrr@10']:.3f} | {r['seconds']} |")
    md.append(f"\n{len(gold)} development queries, {len(items)} indexed items "
              f"({sum(i['kind'] == 'rec' for i in items)} recommendations, {sum(i['kind'] == 'chunk' for i in items)} rationale chunks).")
    (INDEX / "model_comparison.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"\nSelected: {best}  (saved data/index/model_comparison.json and .md)")
    return report


def build(items: list[dict], key: str, selected_by: str, rebuild: bool) -> None:
    fp = fingerprint(items, key)
    cfg_path = INDEX / "config.json"
    if cfg_path.exists() and not rebuild:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        if cfg.get("fingerprint") == fp and (INDEX / "embeddings.npy").exists():
            print(f"Index is up to date ({cfg['model_key']}, {cfg['n_items']} items). Nothing to do.")
            return
    print(f"Building index with {key} for {len(items)} items ...")
    t0 = time.time()
    emb = make_embedder(key)
    vecs = emb.docs(items)
    INDEX.mkdir(parents=True, exist_ok=True)
    np.save(INDEX / "embeddings.npy", vecs)
    with (INDEX / "items.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for it in items:
            f.write(json.dumps({k: v for k, v in it.items()}, ensure_ascii=False) + "\n")
    cfg = {"model_key": key, "model_name": MODELS.get(key, {"name": key})["name"], "similarity": emb.similarity,
           "dim": int(vecs.shape[1]), "n_items": len(items), "fingerprint": fp, "selected_by": selected_by,
           "built": time.strftime("%Y-%m-%d %H:%M"), "seconds": round(time.time() - t0, 1)}
    cfg_path.write_text(json.dumps(cfg, indent=1), encoding="utf-8")
    print(f"Saved data/index/embeddings.npy {vecs.shape}, items.jsonl, config.json ({cfg['seconds']}s)")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--compare", action="store_true", help="run the model comparison again")
    ap.add_argument("--model", choices=list(MODELS) + ["fake"], help="build with this model, skipping selection")
    ap.add_argument("--rebuild", action="store_true", help="rebuild even if the index is up to date")
    ap.add_argument("--query", help="search the index and print the top results")
    ap.add_argument("--eval-benchmark", action="store_true",
                    help="report retrieval scores of the built index on the benchmark (evaluation only)")
    ap.add_argument("-k", type=int, default=5)
    ap.add_argument("--candidates", nargs="+", default=list(MODELS), help=argparse.SUPPRESS)
    args = ap.parse_args()

    if args.eval_benchmark:
        r = Retriever()
        items_ = r.items
        gold = gold_relevance(items_, BENCHMARK)
        res = evaluate(r.emb, r.embedder, items_, gold)
        print(f"Benchmark retrieval ({r.cfg['model_key']}, {res['cases']} queries): recall@5 {res['recall@5']:.3f}  "
              f"recall@10 {res['recall@10']:.3f}  MRR@10 {res['mrr@10']:.3f}")
        return
    if args.query:
        r = Retriever()
        print(f"model: {r.cfg['model_key']}")
        for h in r.search(args.query, args.k):
            print(f"  {h['score']:.3f}  {h['id']:58s} p{h['page']}  {h['text'][:110]}")
        return

    items = load_items()
    comparison_file = INDEX / "model_comparison.json"
    if args.model:
        key, selected_by = args.model, "manual (--model)"
    else:
        if args.compare or not comparison_file.exists():
            compare(items, args.candidates)
        else:
            print(f"Using the saved comparison ({comparison_file.relative_to(ROOT)}); --compare to run it again.")
        key, selected_by = json.loads(comparison_file.read_text(encoding="utf-8"))["selected"], "comparison"
    build(items, key, selected_by, args.rebuild)


if __name__ == "__main__":
    main()