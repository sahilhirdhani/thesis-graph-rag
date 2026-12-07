"""
chunk_rationale.py — File 2 of the CKD GraphRAG pipeline.

Extracts the explanatory text of each guideline (rationale, committee
discussion, evidence summaries) as chunks of at most ~220 words, and links
every chunk to the recommendation IDs it explains. These chunks are used to
explain *why* an answer was given; they never create recommendations.

Location:  <project>/src/ingest/chunk_rationale.py
Needs:     <project>/data/processed/recommendations.jsonl   (run ingest.py first)
Output:    <project>/data/processed/rationale_chunks.jsonl  (overwritten on every full run)

Usage (from the project root):
    python src/ingest/chunk_rationale.py                    # all sources, write JSONL
    python src/ingest/chunk_rationale.py --source nice_ng203 # print one source, write nothing

How chunks are linked to recommendations (field `link_method`):
    anchored     text directly follows the rec(s) it explains (KDIGO chapter text, UKKA "Rationale")
    box          NICE "Why the committee made..." / "How ... might affect practice" box,
                 linked to every rec since the previous box
    section      section introduction, linked to all recs in that section (KDIGO)
    heading_map  ADA discussion section, linked by an explicit heading -> topic map (ADA_SECTIONS)
    none         no confident link; still embedded and retrievable by similarity
Recommendation numbers mentioned in a chunk's text are always added to its rec_ids.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ingest as ing  # type:ignore  (shared PDF helpers and patterns)

REC_FILE = ing.ROOT / "data" / "processed" / "recommendations.jsonl"
OUT = ing.ROOT / "data" / "processed" / "rationale_chunks.jsonl"
MAX_WORDS = 220
MIN_WORDS = 25


# --------------------------------------------------------------------------- #
# Shared helpers
# --------------------------------------------------------------------------- #
def load_recs() -> dict[str, dict]:
    if not REC_FILE.exists():
        sys.exit(f"{REC_FILE} not found. Run src/ingest/ingest.py first.")
    with REC_FILE.open(encoding="utf-8") as f:
        return {r["id"]: r for r in map(json.loads, f)}


NOT_PROSE = re.compile(r"^(Reproduced|Adapted|Reprinted|Modified) (with permission|from)|Copyright|"
                       r"Creative Commons|licensed under|creativecommons\.org|^This article is", re.I)


def is_prose(line: str, prev: str) -> bool:
    """Drop the fragments that figures, tables and permission notices leave in extracted text."""
    toks = line.split()
    if NOT_PROSE.search(line):
        return False
    num = sum(bool(re.match(r"^[\d.,/()%–\-:;=<>≥≤±]+[a-z]?$", t)) for t in toks) / max(len(toks), 1)
    if num == 1 or (len(toks) >= 3 and num > 0.5):      # rows of figure/table numbers
        return False
    if len(line) >= 35 or re.search(r"[.:;,)]$", line):
        return True
    return bool(prev) and not re.search(r"[.:;!?]$", prev) and line[:1].islower()


def junk(text: str) -> bool:
    words = text.split()
    if len(words) < MIN_WORDS:
        return True
    alpha = sum(bool(re.match(r"^[A-Za-z][A-Za-z'’\-]*[.,;:)]?$", w)) for w in words)
    return alpha / len(words) < 0.6


def pack(text: str, max_words: int = MAX_WORDS) -> list[str]:
    """Split text into chunks of at most max_words, on sentence boundaries."""
    sents = re.split(r"(?<=[.!?])\s+(?=[A-Z(•])", text)
    out, cur, n = [], [], 0
    for s in sents:
        w = len(s.split())
        if cur and n + w > max_words:
            out.append(" ".join(cur))
            cur, n = [], 0
        cur.append(s)
        n += w
    if cur:
        out.append(" ".join(cur))
    return out


class Chunker:
    """Collects lines for the current chunk and emits finished chunk records."""

    def __init__(self, source: str, recs: dict[str, dict], fix=lambda t: t):
        self.source, self.recs, self.fix = source, recs, fix
        self.local = {r["local_id"]: rid for rid, r in recs.items() if r["source"] == source}
        self.chunks: list[dict] = []
        self.lines: list[str] = []
        self.page = None
        self.heading = ""
        self.rec_ids: list[str] = []
        self.method = "none"
        self.kind = "rationale"

    def add(self, line: str, page: int) -> None:
        prev = self.lines[-1] if self.lines else ""
        if is_prose(line, prev):
            if not self.lines:
                self.page = page
            self.lines.append(line)

    def mentioned(self, text: str) -> list[str]:
        ids = []
        if self.source == "kdigo_2024":
            for kind, num in re.findall(r"(Recommendation|Practice Point)s? (\d+(?:\.\d+)+)", text):
                ids.append(("R" if kind == "Recommendation" else "PP") + num)
            ids += ["R" + n for n in re.findall(r"recommendation \((\d+(?:\.\d+)+)\)", text, re.I)]
        elif self.source == "nice_ng203":
            ids += re.findall(r"recommendations? (1\.\d+\.\d+)", text)
        return [self.local[i] for i in ids if i in self.local]

    def flush(self) -> None:
        if not self.lines:
            return
        text = self.fix(ing.clean("\n".join(self.lines)))
        text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)     # stray glyphs from PDF fonts
        self.lines = []
        if junk(text):
            return
        ids = list(dict.fromkeys(self.rec_ids + self.mentioned(text)))
        method = self.method if self.rec_ids else ("anchored" if ids else "none")
        for part in pack(text):
            if len(part.split()) < MIN_WORDS:
                continue
            n = sum(c["source"] == self.source for c in self.chunks)
            self.chunks.append(dict(
                chunk_id=f"{self.source}:c{n:04d}", source=self.source, rec_ids=ids,
                link_method=method, kind=self.kind, heading=self.heading,
                page=self.page, n_words=len(part.split()), text=part))


# --------------------------------------------------------------------------- #
# KDIGO 2024 — chapter text. Each rec/practice point is repeated in its chapter
# and followed by rationale. A run of consecutive statements forms a "cluster";
# the text after it is linked to the whole cluster.
# --------------------------------------------------------------------------- #
KDIGO_SUBHEAD = re.compile(r"^(Key information|Balance of benefits and harms|Certainty of evidence|"
                           r"Values and preferences|Resource use and costs|Considerations for implementation|"
                           r"Rationale|Special considerations|Pediatric considerations)$", re.I)
KDIGO_BODY_END = re.compile(r"^Chapter 6: Research recommendations")
KDIGO_PAGE_NOISE = re.compile(r"^(chapter \d|S\d{2,3}|www\.kidney-international\.org|Kidney International \(2024\).*)$")


def chunk_kdigo(pages: list[str], recs: dict) -> list[dict]:
    ch = Chunker("kdigo_2024", recs,
                 fix=lambda t: ing.fix_kdigo_symbols(ing.fix_ada_symbols(t)).replace("þ", "+").replace("\x06", "±"))
    by_section: dict[str, list[str]] = {}
    for rid, r in recs.items():
        if r["source"] == "kdigo_2024":
            by_section.setdefault(r["section"].split(" ")[0], []).append(rid)

    known_secs = {"Chapter"} | {".".join(k.split(".")[:n]) for k in by_section for n in (1, 2, 3)}
    seen: set[str] = set()
    in_body = False
    stmt_left = 0             # words of the repeated statement still to skip
    cluster_open = False

    for pno, line in ing.numbered_lines(pages):
        s = line.replace("ﬁ", "fi").replace("ﬂ", "fl").strip()
        if not s or KDIGO_PAGE_NOISE.match(s) or ing.KDIGO_NOISE.match(s):
            continue
        m = ing.KDIGO_HDR.match(s)
        if m:
            lid = ("R" if m.group(1) == "Recommendation" else "PP") + m.group(2)
            if lid in seen and not in_body:
                in_body = True
            seen.add(lid)
            if in_body:
                if not cluster_open:                     # rationale text ended the last cluster
                    ch.flush()
                    ch.rec_ids, cluster_open = [], True
                ch.flush()
                rid = ch.local.get(lid)
                if rid:
                    ch.rec_ids.append(rid)
                    ch.method = "anchored"
                    stmt_left = len(recs[rid]["text"].split()) - len(m.group(3).split())
            continue
        if not in_body:
            continue
        if KDIGO_BODY_END.match(s):
            break
        if ing.KDIGO_SECTION.match(s) and len(s) < 120 and s.split(" ")[0].rstrip(":") in known_secs:
            ch.flush()
            sec = s.split(" ")[0]
            ch.heading = s
            ch.rec_ids = [rid for k, ids in by_section.items() if k == sec or k.startswith(sec + ".")
                          for rid in ids]
            ch.method = "section"
            cluster_open = False
            stmt_left = 0
            continue
        if stmt_left > 0:                                # still inside the repeated statement
            stmt_left -= len(s.split())
            continue
        if KDIGO_SUBHEAD.match(s):
            ch.flush()
            ch.heading = re.sub(r" > .*", "", ch.heading) + " > " + s
            continue
        cluster_open = False
        ch.add(s, pno)
    ch.flush()
    return ch.chunks


# --------------------------------------------------------------------------- #
# NICE NG203 — "Why the committee made the recommendations" and "How the
# recommendations might affect practice" boxes follow a group of recs.
# --------------------------------------------------------------------------- #
NICE_WHY = re.compile(r"^Why the committee (made|did not make)")
NICE_HOW = re.compile(r"^How (the|this) .*(might affect|affect) practice")


def _nice_is_heading(lines: list[tuple[int, str]], i: int) -> bool:
    """A short unpunctuated line followed by a rec number or another heading."""
    s = lines[i][1]
    if len(s) > 80 or re.search(r"[.,;:)]$", s) or not s[:1].isupper():
        return False
    for _, nxt in lines[i + 1: i + 4]:
        if ing.NICE_ID.match(nxt) or ing.NICE_SECTION.match(nxt):
            return True
        if not re.search(r"[.,;:)]$", nxt) and len(nxt) < 80 and nxt[:1].isupper():
            continue
        return False
    return False


def chunk_nice(pages: list[str], recs: dict) -> list[dict]:
    ch = Chunker("nice_ng203", recs)
    lines = [(p, l.strip()) for p, l in ing.numbered_lines(pages)]
    lines = [(p, s) for p, s in lines if s and not ing.NICE_NOISE.match(s)]
    start = next(i for i, (_, s) in enumerate(lines) if s == "Recommendations")
    since_box: list[str] = []
    mode = None                                          # None | "why" | "how"

    for i in range(start + 1, len(lines)):
        pno, s = lines[i]
        if s.startswith("Recommendations for research"):
            break
        if ing.NICE_ID.match(s) or ing.NICE_SECTION.match(s):
            if mode:
                ch.flush()
                since_box, mode = [], None
            if ing.NICE_SECTION.match(s):
                ch.heading = s
            rid = ch.local.get(s)
            if rid:
                since_box.append(rid)
            continue
        if NICE_WHY.match(s) or NICE_HOW.match(s):
            ch.flush()
            mode = "why" if NICE_WHY.match(s) else "how"
            ch.kind = "rationale" if mode == "why" else "implementation"
            ch.rec_ids, ch.method = list(since_box), "box"
            ch.heading = re.sub(r" > .*", "", ch.heading) + " > " + s
            continue
        if mode:
            if mode == "how" and _nice_is_heading(lines, i):
                ch.flush()
                since_box, mode = [], None
                continue
            ch.add(s, pno)
    ch.flush()
    return ch.chunks


# --------------------------------------------------------------------------- #
# UKKA 2023 — body text: each block of numbered recs is followed by
# "Rationale". The raw text interleaves the summary tables and two columns,
# so (1) table lines are removed by matching them against the -layout tables,
# and (2) each body rec is matched to its table record by text similarity.
# --------------------------------------------------------------------------- #
UKKA_BODY_REC = re.compile(r"^(\d)\. ((We|In|When|There|Any) .*)$")
UKKA_ADHF = re.compile(r"^We suggest initiating SGLT-2 inhibition in people with")
UKKA_PAGE_NOISE = re.compile(r"^(Roddick et al\..*|\(2023\) 24:310|Page \d+ of 18|BMC Nephrology|[*†].*|[ab])$")


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("​", "").replace("­", "")).strip()


def _simple(s: str) -> str:
    """Lower-case letters and digits only, for fuzzy matching across extraction modes."""
    return re.sub(r"[^a-z0-9]+", " ", ing.clean(s).lower().replace("-", "")).strip()


def _ukka_table_text(layout_pages: list[str]) -> tuple[str, set[str]]:
    out, in_table = [], False
    for line in "\f".join(layout_pages).splitlines():
        s = line.strip()
        if re.match(r"^Table \d", s):
            in_table = True
        elif in_table and (s.startswith("Roddick et al.")
                           or sum(len(seg) >= 20 for seg in re.split(r"\s{6,}", s)) >= 2):
            in_table = False                                  # two prose columns = body text again
        if in_table:
            out.append(_norm(s))
    blob = "\n".join(out)
    return _simple(re.sub(r"-\n", "", blob).replace("\n", " ")), {_simple(l) for l in out}


def chunk_ukka(pages: list[str], recs: dict) -> list[dict]:
    ch = Chunker("ukka_2023", recs)
    table_blob, table_lines = _ukka_table_text(ing.pdf_pages(ing.find_pdf(ing.SOURCES["ukka_2023"]["file"]), layout=True))
    ukka = {rid: _simple(r["text"]) for rid, r in recs.items() if r["source"] == "ukka_2023"}

    body_heading = ""                                    # updated by the loop below

    def match_rec(stmt_text: str) -> str | None:
        """Best fuzzy match of a body statement to a table record; ties (UKKA repeats
        some statements word for word) are broken by the current body heading."""
        t = _simple(re.sub(r"\((Grade )?\d[A-D]\).*", "", stmt_text))
        score = {rid: difflib.SequenceMatcher(None, t, txt[: len(t) + 15]).ratio() for rid, txt in ukka.items()}
        top = max(score.values())
        if top < 0.65:
            return None
        tied = [rid for rid, v in score.items() if v >= top - 0.01]
        if len(tied) > 1:
            group = "people_without_dm" if "without" in body_heading else "people_with_type_2_dm"
            tied = [rid for rid in tied if group in rid] or tied
        return tied[0]

    started, in_rationale, cluster_open = False, False, False
    stmt: list[str] | None = None                       # body rec statement being collected
    prev_heading = False

    def end_stmt() -> None:
        nonlocal stmt
        if stmt:
            rid = match_rec(" ".join(stmt))
            if rid and rid not in ch.rec_ids:
                ch.rec_ids.append(rid)
                ch.heading = recs[rid]["section"]
        stmt = None

    for pno, line in ing.numbered_lines(pages):
        s = _norm(line)
        if not s or UKKA_PAGE_NOISE.match(s):
            continue
        if not started:
            started = s.startswith("Recommendations for use of SGLT")
            if not started:
                continue
        if s.startswith(("Supplementary Information", "Acknowledgements", "Clinical research and audit")):
            break
        if prev_heading and s[:1].islower():                  # wrapped second line of a body heading
            body_heading += " " + s
            prev_heading = False
            continue
        prev_heading = False
        body = UKKA_BODY_REC.match(s) or ("heart failure" in body_heading and UKKA_ADHF.match(s))
        if body:
            end_stmt()
            if not cluster_open:
                ch.flush()
                ch.rec_ids, cluster_open = [], True
            stmt = [body.group(2) if body.re is UKKA_BODY_REC else s]
            in_rationale = False
            continue
        if s.startswith("Recommendations for"):
            body_heading, prev_heading = s, True
            end_stmt()
            ch.flush()
            ch.rec_ids, cluster_open, in_rationale = [], False, False
            continue
        if s == "Rationale":
            end_stmt()
            ch.flush()
            in_rationale, cluster_open = True, False
            ch.method = "anchored"
            continue
        if stmt is not None:
            if s.startswith(("Table ", "Fig.")):
                end_stmt()
            else:
                stmt.append(s)
                if re.search(r"\((Grade )?\d[A-D]\)", s):
                    end_stmt()
                continue
        if not in_rationale:
            continue
        t = _simple(s)
        if (len(t) >= 15 and t in table_blob) or t in table_lines:   # line belongs to a summary table
            continue
        if s.startswith("Fig.") or "licensed under" in s:
            continue
        ch.add(s, pno)
    end_stmt()
    ch.flush()
    for c in ch.chunks:
        if c["rec_ids"]:
            c["heading"] = recs[c["rec_ids"][0]]["section"] + " > Rationale"
    return ch.chunks


# --------------------------------------------------------------------------- #
# ADA Section 11 — discussion text after the recommendations. No per-rec
# rationale, so each section heading is mapped to the recs on its topic.
# Review this map: it is the only hand-written link in the file.
# --------------------------------------------------------------------------- #
ADA_SKIP_BLOCKS = [   # figure/table captions inside the discussion
    (re.compile(r"^Figure 11\.\d\s*[—–-]"), re.compile(r"de Boer et al\. \(1\)\.$")),
    (re.compile(r"^Table 11\.\d\s*[—–-]"), re.compile(r"(25\(OH\)D|hydroxyvitamin D|parathyroid hormone|antagonist|"
                                                       r"creatinine ratio|et al\. \(\d+\))\.$")),
]
ADA_SKIP_MAX = 40       # a caption never runs longer; stop skipping if the end pattern is missed

ADA_SECTIONS: list[tuple[str, str, str]] = [
    # (start of heading line, canonical heading, regex over rec text of the same ADA edition)
    ("EPIDEMIOLOGY OF", "Epidemiology of diabetes and CKD", r"(?!)"),        # background: no rec link
    ("ASSESSMENT OF ALBUMINURIA", "Assessment of albuminuria and eGFR", r"\(e\.g\., spot|spot urine"),
    ("DIAGNOSIS OF", "Diagnosis of CKD in diabetes", r"etiology"),
    ("STAGING OF CHRONIC", "Staging of CKD", r"1–4 times per year"),
    ("ACUTE KIDNEY INJURY", "Acute kidney injury", r"serum creatinine \(≤30%\)"),
    ("SURVEILLANCE", "Surveillance", r"[Mm]onitor|by ≥30%|reduction of 30%"),
    ("Prevention", "Surveillance > Prevention", r"primary prevention|glucose management|blood pressure (control|management)"),
    ("INTERVENTIONS", "Interventions", r"(?!)"),
    ("Nutrition", "Interventions > Nutrition", r"protein intake"),
    ("Glycemic Goals", "Interventions > Glycemic goals", r"glucose management"),
    ("Blood Pressure and Use of ACE", "Interventions > Blood pressure, ACE inhibitors and ARBs",
     r"ACE inhibitor|blood pressure|renin-angiotensin|antihypertensive"),
    ("Direct Renal Effects of Glucose", "Interventions > Direct kidney effects of glucose-lowering drugs",
     r"SGLT2|sodium–glucose|glucagon-like"),
    ("Direct Kidney Effects of", "Interventions > Direct kidney effects of glucose-lowering drugs",
     r"SGLT2|sodium–glucose|glucagon-like"),
    ("Selection of Glucose-Lowering", "Interventions > Selection of glucose-lowering drugs in CKD",
     r"SGLT2|sodium–glucose|glucagon-like"),
    ("Renal and Cardiovascular Outcomes", "Interventions > MRAs in CKD", r"mineralocorticoid|MRA"),
    ("REFERRAL TO A NEPHROLOGIST", "Referral to a nephrologist", r"nephrologist"),
]


def column_pages(pdf: Path, cuts: list[float]) -> list[str]:
    """Rebuild page text in true reading order for multi-column journal layouts.
    pdftotext's default order interleaves columns, so we take its text blocks with
    coordinates and order them column by column, top to bottom. `cuts` are the x
    positions (pt) separating columns: ADA has three columns (x ≈ 50, 220, 390),
    UKKA two (x ≈ 57, 305)."""
    import html
    import subprocess
    res = subprocess.run(["pdftotext", "-enc", "UTF-8", "-bbox-layout", str(pdf), "-"],
                         capture_output=True, check=True)
    doc = res.stdout.decode("utf-8")
    pages = []
    for page in re.findall(r"<page [^>]*>(.*?)</page>", doc, re.S):
        blocks = []
        for bx, by, body in re.findall(r'<block xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>(.*?)</block>', page, re.S):
            col = sum(float(bx) >= c for c in cuts)
            lines = [" ".join(html.unescape(w) for w in re.findall(r"<word [^>]*>(.*?)</word>", ln))
                     for ln in re.findall(r"<line [^>]*>(.*?)</line>", body, re.S)]
            blocks.append((col, float(by), "\n".join(lines)))
        pages.append("\n".join(t for _, _, t in sorted(blocks, key=lambda b: (b[0], b[1]))))
    return pages


def chunk_ada(pages: list[str], recs: dict, source: str) -> list[dict]:
    """ADA has no per-rec rationale: each discussion section is linked to the recs
    on its topic via ADA_SECTIONS. Review that table: it is the only hand-written link."""
    ch = Chunker(source, recs, fix=ing.fix_ada_symbols)
    own = {rid: r["text"] for rid, r in recs.items() if r["source"] == source}
    started, skip_end, skipped = False, None, 0
    just_after_heading = False                       # wrapped heading lines follow immediately

    for pno, line in ing.numbered_lines(pages):
        s = line.strip().replace("\ufb01", "fi").replace("\ufb02", "fl")
        if not started:
            started = s.startswith("EPIDEMIOLOGY OF")
            if not started:
                continue
        if s == "References":
            break
        if skip_end is not None:
            skipped += 1
            if skip_end.search(s) or skipped > ADA_SKIP_MAX:
                skip_end = None
            continue
        hit = next((e for st, e in ADA_SKIP_BLOCKS if st.search(s)), None)
        if hit is not None:
            skip_end, skipped = hit, 0
            continue
        sec = next((x for x in ADA_SECTIONS if s.startswith(x[0]) and len(s) < 70), None)
        if sec:
            ch.flush()
            ch.heading = sec[1]
            ch.rec_ids = [rid for rid, t in own.items() if re.search(sec[2], t)]
            ch.method = "heading_map" if ch.rec_ids else "none"
            ch.kind = "discussion"
            just_after_heading = True
            continue
        # skip the wrapped remainder of a multi-line heading
        if s and (s.isupper() or (just_after_heading and len(s) < 45 and not re.search(r"[.,;:]$", s)
                                  and sum(w[:1].isupper() for w in s.split()) >= max(1, len(s.split()) - 1)
                                  and not ch.lines)):
            continue
        if not s or ing.ADA_NOISE.match(s):
            continue
        just_after_heading = False
        ch.add(s, pno)
    ch.flush()
    return ch.chunks


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def chunk_source(key: str, recs: dict) -> list[dict]:
    if key == "ukka_2023":
        return chunk_ukka(column_pages(ing.find_pdf(ing.SOURCES[key]["file"]), [290]), recs)
    pages = ing.pdf_pages(ing.find_pdf(ing.SOURCES[key]["file"]))
    if key == "kdigo_2024":
        return chunk_kdigo(pages, recs)
    if key == "nice_ng203":
        return chunk_nice(pages, recs)
    if key.startswith("ada_"):
        return chunk_ada(column_pages(ing.find_pdf(ing.SOURCES[key]["file"]), [200, 375]), recs, key)
    raise KeyError(key)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=ing.SOURCES)
    args = ap.parse_args()

    recs = load_recs()
    keys = [args.source] if args.source else list(ing.SOURCES)
    chunks: list[dict] = []
    for key in keys:
        cs = chunk_source(key, recs)
        chunks.extend(cs)
        n_recs = sum(r["source"] == key for r in recs.values())
        linked = {rid for c in cs for rid in c["rec_ids"]}
        methods = {}
        for c in cs:
            methods[c["link_method"]] = methods.get(c["link_method"], 0) + 1
        words = sum(c["n_words"] for c in cs)
        print(f"{key:12s} {len(cs):4d} chunks, {words:6d} words | recs with rationale: "
              f"{len(linked):3d}/{n_recs} | {methods}")

    if args.source:
        for c in chunks:
            print(f"\n[{c['chunk_id']}] p{c['page']} {c['link_method']} {c['kind']} | {c['heading']}")
            print(f"  rec_ids: {[r.split(':', 1)[1] for r in c['rec_ids']]}")
            print(f"  {c['text']}")
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="\n") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"\nWrote {len(chunks)} chunks to {OUT.relative_to(ing.ROOT)}")


if __name__ == "__main__":
    main()