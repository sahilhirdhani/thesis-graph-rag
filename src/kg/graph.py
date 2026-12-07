"""
graph.py — File 5 of the CKD GraphRAG pipeline.

Builds the knowledge graph from the processed data and computes conflicts
between rules. The graph is built in memory (NetworkX), saved as a frozen
snapshot (data/processed/kg.json), and optionally loaded into Neo4j.

Node labels and key properties
    Source          key, org, year, region, title
    Recommendation  id, source, local_id, kind, text, strength, evidence, grade_raw, section, page
    Rule            id, rec_id, index                        (one scenario of a recommendation; conditions are AND)
    Condition       id, var, op, value                       (shared between rules that test the same thing)
    Variable        name, type, group, unit, values, question, safety
    Action          id, verb, detail                         (one per rule)
    Intervention    name                                     (e.g. SGLT2i, ACEi_ARB, BP_target)
    Chunk           id, source, heading, page, kind, link_method, text

Edges
    (Recommendation)-[:FROM]->(Source)
    (Recommendation)-[:HAS_RULE]->(Rule)
    (Rule)-[:REQUIRES]->(Condition)-[:ON]->(Variable)
    (Rule)-[:RECOMMENDS]->(Action)-[:TARGETS]->(Intervention)
    (Chunk)-[:EXPLAINS]->(Recommendation)
    (Recommendation)-[:SUPERSEDES]->(Recommendation)          ADA 2025 -> ADA 2024 (ADA_EDITION_MAP)
    (Rule)-[:CONFLICTS_WITH {conflict_type, intervention, same_source}]->(Rule)   computed below

Conflicts between two rules on the same Intervention whose conditions can both be
true for one patient:
    directional   contradicting actions (see OPPOSITE, e.g. start vs stop, target vs avoid)
    threshold     same aim, different values, different guidelines (e.g. BP target <120 vs <140)
Edition changes are not rule conflicts: each ADA 2025 rec has a SUPERSEDES edge to the
2024 rec(s) it replaces, flagged rules_changed / grade_changed / text_changed.
"Applicability" differences (one guideline covers a patient, another is silent) depend
on the patient's facts and are detected at query time by the evaluator, not here.

Location: <project>/src/kg/graph.py
Needs:    data/processed/recommendations.jsonl, rationale_chunks.jsonl, rules.json, sources.json
Output:   data/processed/kg.json, data/processed/conflicts.json (readable list for review)

Usage (from the project root):
    python src/kg/graph.py                 # build, save kg.json + conflicts.json, print summary
    python src/kg/graph.py --neo4j         # also load into Neo4j (reads NEO4J_URI/USER/PASSWORD from .env)
    python src/kg/graph.py --graphml       # also write data/processed/kg.graphml (Gephi, yEd)
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from itertools import combinations
from pathlib import Path
from typing import Any

import networkx as nx

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_rules import TARGETS  # type:ignore
from variables import G_BANDS, VARIABLES  # type:ignore

PROC = ROOT / "data" / "processed"
KG_FILE = PROC / "kg.json"
CONFLICT_FILE = PROC / "conflicts.json"

# Verb pairs that contradict each other. "avoid" means do not START, so it only
# contradicts start/target, not continue/do_not_modify (which apply once on the drug).
OPPOSITE = {frozenset(p) for p in [("start", "avoid"), ("start", "stop"), ("start", "withhold"),
                                   ("continue", "stop"), ("continue", "withhold"),
                                   ("do_not_modify", "stop"), ("do_not_modify", "withhold"),
                                   ("target", "avoid"), ("target", "stop")]}

# ADA 2025 rec -> the ADA 2024 rec(s) it replaces. Text similarity cannot do this
# reliably (11.5a-c and 11.6-11.10 were renumbered and rewritten); 11.6 (2025) is new.
ADA_EDITION_MAP = {
    "11.1a": ["11.1a"], "11.1b": ["11.1b"], "11.2": ["11.2"], "11.3": ["11.3"],
    "11.4a": ["11.4a"], "11.4b": ["11.4b"], "11.4c": ["11.4c"], "11.4d": ["11.4d"],
    "11.5a": ["11.5a", "11.5b"],      # SGLT2i: 2024 split by albuminuria, 2025 unified (Grade A)
    "11.5b": ["11.5c"],               # GLP-1 RA: 2024 "consider", 2025 standalone recommendation
    "11.5c": ["11.5d", "11.5c"],      # ns-MRA
    "11.7": ["11.6"], "11.8": ["11.7"], "11.9": ["11.8"], "11.10": ["11.9"],
}


# --------------------------------------------------------------------------- #
# Loading
# --------------------------------------------------------------------------- #
def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_inputs(include_failed: bool) -> tuple[dict, list, dict, dict]:
    for f in ("recommendations.jsonl", "rationale_chunks.jsonl", "rules.json", "sources.json"):
        if not (PROC / f).exists():
            sys.exit(f"Missing data/processed/{f}. Run the earlier pipeline steps first.")
    recs = {r["id"]: r for r in read_jsonl(PROC / "recommendations.jsonl")}
    chunks = read_jsonl(PROC / "rationale_chunks.jsonl")
    rules_doc = json.loads((PROC / "rules.json").read_text(encoding="utf-8"))
    rules = {rid: v for rid, v in rules_doc["recs"].items()
             if rid in recs and (include_failed or v["status"] != "failed")}
    sources = json.loads((PROC / "sources.json").read_text(encoding="utf-8"))
    return recs, chunks, rules, sources


def cond_id(c: dict) -> str:
    return f"cond:{c['var']}|{c['op']}|{json.dumps(c['value'])}"


# --------------------------------------------------------------------------- #
# Build
# --------------------------------------------------------------------------- #
def build(recs: dict, chunks: list, rules: dict, sources: dict) -> nx.MultiDiGraph:
    G = nx.MultiDiGraph()
    for key, s in sources.items():
        G.add_node(f"src:{key}", label="Source", key=key, **s)
    for v in VARIABLES.values():
        G.add_node(f"var:{v.name}", label="Variable", name=v.name, type=v.type, group=v.group,
                   unit=v.unit or "", values=list(v.values), question=v.question, safety=v.safety)
    for t in TARGETS:
        G.add_node(f"int:{t}", label="Intervention", name=t)

    for rid, r in recs.items():
        G.add_node(f"rec:{rid}", label="Recommendation", id=rid, source=r["source"], local_id=r["local_id"],
                   kind=r["kind"], text=r["text"], strength=r["strength"] or "", evidence=r["evidence"] or "",
                   grade_raw=r["grade_raw"] or "", year_tag=r.get("year_tag") or "",
                   section=r["section"], page=r["page"],
                   rule_status=rules.get(rid, {}).get("status", "none"))
        G.add_edge(f"rec:{rid}", f"src:{r['source']}", key="FROM", type="FROM")

    for rec_id, entry in rules.items():
        for n, rule in enumerate(entry["rules"], 1):
            rule_id = f"rule:{rec_id}#{n}"
            G.add_node(rule_id, label="Rule", id=rule_id, rec_id=rec_id, index=n,
                       source=recs[rec_id]["source"], status=entry["status"],
                       unmodelled=list(rule.get("unmodelled") or []))
            G.add_edge(f"rec:{rec_id}", rule_id, key="HAS_RULE", type="HAS_RULE")
            for c in rule["conditions"]:
                cid = cond_id(c)
                if cid not in G:
                    G.add_node(cid, label="Condition", id=cid, var=c["var"], op=c["op"], value=c["value"])
                    G.add_edge(cid, f"var:{c['var']}", key="ON", type="ON")
                G.add_edge(rule_id, cid, key="REQUIRES", type="REQUIRES")
            act_id = f"act:{rec_id}#{n}"
            a = rule["action"]
            G.add_node(act_id, label="Action", id=act_id, verb=a["verb"], target=a["target"], detail=a["detail"])
            G.add_edge(rule_id, act_id, key="RECOMMENDS", type="RECOMMENDS")
            G.add_edge(act_id, f"int:{a['target']}", key="TARGETS", type="TARGETS")

    for c in chunks:
        cid = f"chunk:{c['chunk_id']}"
        G.add_node(cid, label="Chunk", id=c["chunk_id"], source=c["source"], heading=c["heading"],
                   page=c["page"], kind=c["kind"], link_method=c["link_method"], text=c["text"])
        for rid in c["rec_ids"]:
            if rid in recs:
                G.add_edge(cid, f"rec:{rid}", key="EXPLAINS", type="EXPLAINS", method=c["link_method"])

    def signature(rec_id: str) -> set:
        return {(json.dumps(sorted((c["var"], c["op"], json.dumps(c["value"])) for c in r["conditions"])),
                 r["action"]["verb"], r["action"]["target"]) for r in rules.get(rec_id, {}).get("rules", [])}

    for new, olds in ADA_EDITION_MAP.items():
        for old in olds:
            a, b = f"rec:ada_2025:{new}", f"rec:ada_2024:{old}"
            if a in G and b in G:
                rn, ro = recs[f"ada_2025:{new}"], recs[f"ada_2024:{old}"]
                G.add_edge(a, b, key="SUPERSEDES", type="SUPERSEDES",
                           rules_changed=signature(f"ada_2025:{new}") != signature(f"ada_2024:{old}"),
                           grade_changed=rn["grade_raw"] != ro["grade_raw"],
                           text_changed=rn["text"] != ro["text"])
    return G


# --------------------------------------------------------------------------- #
# Conflict detection
# --------------------------------------------------------------------------- #
INF = math.inf
_G_EDGES = {c: lo for lo, c in G_BANDS}                       # lower eGFR bound of each G category
_G_ORDER = ["G5", "G4", "G3b", "G3a", "G2", "G1"]
_A_BOUNDS = {"A1": (0.0, 3.0), "A2": (3.0, 30.0), "A3": (30.0, INF)}


def _canonical(c: dict) -> tuple[str, str, Any]:
    """Rewrite derived-variable conditions onto their inputs so rules written either
    way can be compared (e.g. ckd_g_category in [G3a, G3b] -> eGFR between 30 and 60)."""
    var, op, val = c["var"], c["op"], c["value"]
    if var == "ckd_g_category":
        cats = [val] if op == "eq" else val if op == "in" else [g for g in _G_ORDER if g != val]
        idx = sorted(_G_ORDER.index(g) for g in cats)
        if idx == list(range(idx[0], idx[-1] + 1)):          # contiguous categories -> one eGFR interval
            lo = _G_EDGES[_G_ORDER[idx[0]]]
            hi = _G_EDGES[_G_ORDER[idx[-1] + 1]] if idx[-1] + 1 < len(_G_ORDER) else INF
            return "eGFR", "interval", (lo, True, hi, False)
    if var == "uacr_a_category" and op in ("eq", "in"):
        cats = [val] if op == "eq" else val
        lo, hi = min(_A_BOUNDS[a][0] for a in cats), max(_A_BOUNDS[a][1] for a in cats)
        return "uACR", "interval", (lo, True, hi, hi == INF)
    if var == "has_diabetes":
        return "diabetes_type", "set", {"T1", "T2"} if val else {"none"}
    if var == "age_group" and op == "eq":
        return "age", "interval", (18, True, INF, False) if val == "adult" else (0, True, 18, False)
    return var, op, val


def _constraint(var: str, op: str, val: Any):
    """Turn one condition into ('interval', lo, lo_closed, hi, hi_closed) or ('set', allowed)."""
    v = VARIABLES[var]
    if op == "interval":
        return ("interval",) + tuple(val)
    if op == "set":
        return ("set", set(val))
    if v.type == "number":
        if op == "eq":
            return ("interval", val, True, val, True)
        if op == "between":
            return ("interval", val[0], True, val[1], True)
        return {"lt": ("interval", -INF, False, val, False), "le": ("interval", -INF, False, val, True),
                "gt": ("interval", val, False, INF, False), "ge": ("interval", val, True, INF, False)}[op]
    universe = set(v.values) if v.type == "category" else {True, False}
    if op == "eq":
        return ("set", {val})
    if op == "ne":
        return ("set", universe - {val})
    return ("set", set(val))                                  # in


def _intersect(a, b):
    if a[0] == "set":
        s = a[1] & b[1]
        return ("set", s) if s else None
    _, lo1, lc1, hi1, hc1 = a
    _, lo2, lc2, hi2, hc2 = b
    lo, lc = max((lo1, lc1), (lo2, lc2), key=lambda t: (t[0], not t[1]))
    hi, hc = min((hi1, hc1), (hi2, hc2), key=lambda t: (t[0], t[1]))
    if lo < hi or (lo == hi and lc and hc):
        return ("interval", lo, lc, hi, hc)
    return None


def jointly_satisfiable(conds_a: list[dict], conds_b: list[dict]) -> bool:
    """True if one patient could meet both condition sets (per-variable check)."""
    state: dict[str, tuple] = {}
    for c in conds_a + conds_b:
        var, op, val = _canonical(c)
        con = _constraint(var, op, val)
        state[var] = con if var not in state else _intersect(state[var], con)
        if state[var] is None:
            return False
    return True


def find_conflicts(G: nx.MultiDiGraph) -> list[dict]:
    rules_by_target: dict[str, list[dict]] = {}
    for n, d in G.nodes(data=True):
        if d.get("label") != "Rule":
            continue
        act = next(G.nodes[t] for t in G.successors(n) if G.nodes[t]["label"] == "Action")
        conds = [G.nodes[t] for t in G.successors(n) if G.nodes[t]["label"] == "Condition"]
        rules_by_target.setdefault(act["target"], []).append(
            {"id": n, "rec_id": d["rec_id"], "source": d["source"], "verb": act["verb"],
             "detail": act["detail"], "conditions": conds, "unmodelled": d.get("unmodelled") or []})

    out = []
    for target, rules in rules_by_target.items():
        if target == "other":
            continue
        for a, b in combinations(rules, 2):
            if a["rec_id"] == b["rec_id"]:
                continue
            sources = {a["source"], b["source"]}
            if "ada_2024" in sources:
                continue                                        # older edition: handled by SUPERSEDES
            if frozenset((a["verb"], b["verb"])) in OPPOSITE:
                kind = "directional"
            elif a["verb"] == b["verb"] == "target" and a["detail"] != b["detail"] and len(sources) == 2:
                kind = "threshold"                              # same aim, different values, different guidelines
            else:
                continue
            if not jointly_satisfiable(a["conditions"], b["conditions"]):
                continue
            out.append({"type": kind, "kind": conflict_kind(kind, a, b), "target": target,
                        "same_source": a["source"] == b["source"],
                        "a": a["id"], "b": b["id"], "a_verb": a["verb"], "b_verb": b["verb"],
                        "a_detail": a["detail"], "b_detail": b["detail"]})
    return out


NEGATIVE = {"avoid", "stop", "withhold", "reduce_dose"}


def _vars(rule: dict) -> set[str]:
    """Canonical variables a rule tests, ignoring conditions on a default value (age_group = adult)."""
    from variables import VARIABLES # type:ignore
    out = set()
    for c in rule["conditions"]:
        d = VARIABLES[c["var"]].default
        if d is not None and c["op"] in ("eq", "in") and c["value"] in (d, [d]):
            continue
        out.add(_canonical(c)[0])
    return out


def conflict_kind(kind: str, a: dict, b: dict) -> str:
    """'disagreement': two guidelines give different advice for the same kind of patient.
    'exception':  a restriction (avoid/stop/withhold/...) that applies under an extra condition the
                  other rule does not consider (pregnancy, K+ > 5, fasting, ...), or any pair within one
                  guideline, or a rule whose condition cannot be checked (unmodelled). That is 'X unless Y',
                  not a disagreement between guidelines."""
    if a["source"] == b["source"] or a.get("unmodelled") or b.get("unmodelled"):
        return "exception"
    if kind == "threshold":
        return "disagreement"
    neg, pos = (a, b) if a["verb"] in NEGATIVE else (b, a)
    if neg["verb"] not in NEGATIVE:
        return "disagreement"
    return "disagreement" if _vars(neg) <= _vars(pos) else "exception"


def add_conflicts(G: nx.MultiDiGraph, conflicts: list[dict]) -> None:
    for c in conflicts:
        G.add_edge(c["a"], c["b"], key=f"CONFLICTS_WITH:{c['type']}", type="CONFLICTS_WITH",
                   conflict_type=c["type"], intervention=c["target"], same_source=c["same_source"],
                   kind=c["kind"])


# --------------------------------------------------------------------------- #
# Export
# --------------------------------------------------------------------------- #
def save_snapshot(G: nx.MultiDiGraph) -> None:
    data = nx.node_link_data(G, edges="links")
    KG_FILE.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def load_snapshot() -> nx.MultiDiGraph:
    """Used by the engine: load the frozen graph without Neo4j."""
    data = json.loads(KG_FILE.read_text(encoding="utf-8"))
    return nx.node_link_graph(data, directed=True, multigraph=True, edges="links")


def _flat(v: Any) -> Any:
    """Neo4j/GraphML properties must be scalars or homogeneous lists."""
    if v is None:
        return ""
    if isinstance(v, str):
        return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", v)
    if isinstance(v, (int, float, bool)):
        return v
    if isinstance(v, list) and all(isinstance(x, str) for x in v):
        return v
    return json.dumps(v, ensure_ascii=False)


def write_graphml(G: nx.MultiDiGraph) -> Path:
    """GraphML needs one type per attribute name, so every attribute is written as text."""
    def txt(v):
        return _flat(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
    H = nx.MultiDiGraph()
    for n, d in G.nodes(data=True):
        H.add_node(n, **{k: txt(v) for k, v in d.items()})
    for u, v, k, d in G.edges(keys=True, data=True):
        H.add_edge(u, v, key=k, **{kk: txt(vv) for kk, vv in d.items()})
    path = PROC / "kg.graphml"
    nx.write_graphml(H, path)
    return path


def push_neo4j(G: nx.MultiDiGraph, batch: int = 500) -> None:
    """Replace the :KG subgraph in Neo4j with this graph. Other data in the database is untouched."""
    try:
        from neo4j import GraphDatabase
    except ImportError:
        sys.exit("pip install neo4j python-dotenv")
    try:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
    except ImportError:
        pass
    uri = os.environ.get("NEO4J_URI", "bolt://localhost:7687").strip()
    user = os.environ.get("NEO4J_USER", "neo4j").strip()
    pwd = os.environ.get("NEO4J_PASSWORD", "").strip()

    by_label: dict[str, list[dict]] = {}
    for n, d in G.nodes(data=True):
        props = {k: _flat(v) for k, v in d.items() if k != "label"}
        props["uid"] = n
        by_label.setdefault(d["label"], []).append(props)
    by_type: dict[str, list[dict]] = {}
    for u, v, d in G.edges(data=True):
        props = {k: _flat(x) for k, x in d.items() if k != "type"}
        by_type.setdefault(d["type"], []).append({"u": u, "v": v, "props": props})

    driver = GraphDatabase.driver(uri, auth=(user, pwd))
    with driver.session() as s:
        s.run("MATCH (n:KG) CALL { WITH n DETACH DELETE n } IN TRANSACTIONS OF 5000 ROWS")
        s.run("CREATE CONSTRAINT kg_uid IF NOT EXISTS FOR (n:KG) REQUIRE n.uid IS UNIQUE")
        for label, rows in by_label.items():
            for i in range(0, len(rows), batch):
                s.run(f"UNWIND $rows AS r CREATE (n:KG:{label}) SET n = r", rows=rows[i:i + batch])
        for etype, rows in by_type.items():
            for i in range(0, len(rows), batch):
                s.run(f"UNWIND $rows AS r MATCH (a:KG {{uid: r.u}}), (b:KG {{uid: r.v}}) "
                      f"CREATE (a)-[e:{etype}]->(b) SET e = r.props", rows=rows[i:i + batch])
        n_nodes = s.run("MATCH (n:KG) RETURN count(n) AS c").single()["c"]
        n_edges = s.run("MATCH (:KG)-[e]->(:KG) RETURN count(e) AS c").single()["c"]
    driver.close()
    print(f"Neo4j {uri}: {n_nodes} nodes, {n_edges} relationships loaded "
          f"(open http://localhost:7474 and run: MATCH (n:KG) RETURN n LIMIT 100)")


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def summary(G: nx.MultiDiGraph, conflicts: list[dict]) -> None:
    labels: dict[str, int] = {}
    for _, d in G.nodes(data=True):
        labels[d["label"]] = labels.get(d["label"], 0) + 1
    etypes: dict[str, int] = {}
    for _, _, d in G.edges(data=True):
        etypes[d["type"]] = etypes.get(d["type"], 0) + 1
    print("nodes:", dict(sorted(labels.items())))
    print("edges:", dict(sorted(etypes.items())))
    by: dict[str, int] = {}
    for c in conflicts:
        k = f"{c['kind']}/{c['type']}"
        by[k] = by.get(k, 0) + 1
    print("conflicts (rule pairs):", dict(sorted(by.items())) or "none",
          "— 'disagreement' = guidelines differ; 'exception' = X unless Y")
    sup = [d for _, _, d in G.edges(data=True) if d["type"] == "SUPERSEDES"]
    print(f"ADA 2025 -> 2024 supersedes: {len(sup)} links; rules changed {sum(d['rules_changed'] for d in sup)}, "
          f"grade changed {sum(d['grade_changed'] for d in sup)}, wording changed {sum(d['text_changed'] for d in sup)}")
    used_vars = {d["var"] for _, d in G.nodes(data=True) if d["label"] == "Condition"}
    print(f"variables used by rule conditions: {len(used_vars)} of {len(VARIABLES)}")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--neo4j", action="store_true", help="also load the graph into Neo4j")
    ap.add_argument("--graphml", action="store_true", help="also write data/processed/kg.graphml")
    ap.add_argument("--include-failed", action="store_true", help="include rules from failed extractions")
    args = ap.parse_args()

    recs, chunks, rules, sources = load_inputs(args.include_failed)
    G = build(recs, chunks, rules, sources)
    conflicts = find_conflicts(G)
    add_conflicts(G, conflicts)
    save_snapshot(G)

    # readable report: one entry per pair of recommendations (rule-level pairs listed inside)
    grouped: dict[tuple, dict] = {}
    for c in conflicts:
        ra, rb = G.nodes[c["a"]]["rec_id"], G.nodes[c["b"]]["rec_id"]
        key = (c["type"], c["target"], *sorted((ra, rb)))
        g = grouped.setdefault(key, {"kind": c["kind"], "type": c["type"], "target": c["target"],
                                     "same_source": c["same_source"],
                                     "rec_a": key[2], "rec_b": key[3],
                                     "text_a": G.nodes[f"rec:{key[2]}"]["text"][:220],
                                     "text_b": G.nodes[f"rec:{key[3]}"]["text"][:220], "rule_pairs": []})
        g["rule_pairs"].append([c["a"], c["a_verb"], c["b"], c["b_verb"]])
    for g in grouped.values():          # a rec pair is a disagreement if any of its rule pairs is
        g["kind"] = "disagreement" if any(c["kind"] == "disagreement" for c in conflicts
                                          if {G.nodes[c["a"]]["rec_id"], G.nodes[c["b"]]["rec_id"]} == {g["rec_a"], g["rec_b"]}
                                          and c["target"] == g["target"] and c["type"] == g["type"]) else "exception"
    report = sorted(grouped.values(), key=lambda g: (g["kind"] != "disagreement", g["type"], g["target"], g["rec_a"]))
    CONFLICT_FILE.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    nd = sum(g["kind"] == "disagreement" for g in report)
    print(f"{len(report)} conflicting recommendation pairs ({len(conflicts)} rule-level pairs): "
          f"{nd} disagreements between guidelines, {len(report) - nd} exceptions (X unless Y)")

    summary(G, conflicts)
    print(f"\nSaved {KG_FILE.relative_to(ROOT)} and {CONFLICT_FILE.relative_to(ROOT)}")
    if args.graphml:
        print(f"Saved {write_graphml(G).relative_to(ROOT)}")
    if args.neo4j:
        push_neo4j(G)


if __name__ == "__main__":
    main()