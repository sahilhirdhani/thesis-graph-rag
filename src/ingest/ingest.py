"""
ingest.py — File 1 of the CKD GraphRAG pipeline.

Parses five CKD guideline PDFs into one list of recommendation records
(data/recommendations.jsonl). Each guideline gets its own parser because
their formats differ; all of them emit the same `Rec` schema.

Location:  <project>/src/ingest/ingest.py
Input:     <project>/data/guidelines/*.pdf   (original filenames; matched by pattern)
Output:    <project>/data/processed/recommendations.jsonl   (overwritten on every full run)
           <project>/data/processed/sources.json

Usage (from the project root):
    python src/ingest/ingest.py                      # parse all sources, write JSONL
    python src/ingest/ingest.py --source ada_2025    # print one source, write nothing

Requires poppler's `pdftotext` on PATH (Windows: install poppler, add its bin/ to PATH).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # src/ingest/ingest.py -> project root
RAW = ROOT / "data" / "guidelines"
OUT = ROOT / "data" / "processed" / "recommendations.jsonl"

SOURCES = {
    "kdigo_2024": dict(file="KDIGO-2024*.pdf", org="KDIGO", year=2024, region="global",
                       title="KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of CKD"),
    "ada_2024": dict(file="ADA-2024*.pdf", org="ADA", year=2024, region="US",
                     title="ADA Standards of Care 2024, Section 11: CKD and Risk Management"),
    "ada_2025": dict(file="ADA-2025*.pdf", org="ADA", year=2025, region="US",
                     title="ADA Standards of Care 2025, Section 11: CKD and Risk Management"),
    "nice_ng203": dict(file="chronic-kidney-disease-assessment-and-management*.pdf", org="NICE", year=2021, region="UK",
                       title="NICE NG203 Chronic kidney disease: assessment and management"),
    "ukka_2023": dict(file="UK-Kidney-Association*.pdf", org="UKKA", year=2023, region="UK",
                      title="UKKA Clinical Practice Guideline: SGLT-2 Inhibition in Adults with Kidney Disease (2023)"),
}


# --------------------------------------------------------------------------- #
# Record schema
# --------------------------------------------------------------------------- #
@dataclass
class Rec:
    id: str                    # globally unique, e.g. "ada_2025:11.5a"
    source: str                # key into SOURCES
    local_id: str              # the guideline's own number, e.g. "11.5a"
    kind: str                  # recommendation | practice_point
    text: str
    section: str = ""
    strength: str | None = None    # "1"/"2" (KDIGO, UKKA) | "strong"/"conditional"/"TA" (NICE) | None (ADA)
    evidence: str | None = None    # "A"-"E" (ADA), "A"-"D" (KDIGO, UKKA)
    grade_raw: str | None = None   # grade exactly as printed, e.g. "1B", "B", "[2021]"
    year_tag: str | None = None    # NICE only, e.g. "2008, amended 2014"
    page: int | None = None        # 1-based PDF page where the record starts
    warnings: list[str] = field(default_factory=list)


# --------------------------------------------------------------------------- #
# Shared helpers
# --------------------------------------------------------------------------- #
def find_pdf(pattern: str) -> Path:
    """Locate a guideline PDF in data/guidelines by filename pattern."""
    hits = sorted(RAW.glob(pattern))
    if len(hits) != 1:
        found = "\n  ".join(p.name for p in RAW.glob("*.pdf")) or "(none)"
        raise FileNotFoundError(f"Expected exactly one file matching '{pattern}' in {RAW}, "
                                f"found {len(hits)}. PDFs present:\n  {found}")
    return hits[0]


def pdf_pages(pdf: Path, layout: bool = False) -> list[str]:
    """Return the text of each page (pdftotext separates pages with \\f)."""
    args = ["pdftotext", "-enc", "UTF-8"] + (["-layout"] if layout else []) + [str(pdf), "-"]
    try:
        res = subprocess.run(args, capture_output=True, check=True)
    except FileNotFoundError:
        sys.exit("pdftotext not found. Install poppler and add its bin/ folder to PATH.")
    return res.stdout.decode("utf-8").split("\f")


def numbered_lines(pages: list[str]):
    """Yield (page_number, line) for every line in the document."""
    for pno, page in enumerate(pages, start=1):
        for line in page.splitlines():
            yield pno, line


def clean(text: str) -> str:
    """Normalise extraction artefacts common to all sources."""
    text = (text.replace("ﬁ", "fi").replace("ﬂ", "fl")       # ligatures
                .replace("​", "").replace("­", "")           # zero-width / soft hyphen
                .replace("‑", "-").replace("‐", "-"))
    # re-join words hyphenated at a line break, but keep real compound hyphens
    # ("moderately-to-|severely", "self-|management", "low-|dose")
    text = re.sub(r"\b(to|of|and|in|on|or|self|low|high|long|short|well|first|second|dose|end|follow|"
                  r"evidence|risk|age|sex|non|co|pre|post|multi|semi|anti|placebo|population|patient)-\s*\n\s*([a-z])",
                  r"\1-\2", text)
    text = re.sub(r"(\w)-\s*\n\s*([a-z])", r"\1\2", text)
    text = re.sub(r"\s*\n\s*", " ", text)
    text = re.sub(r"\s{2,}", " ", text)
    text = re.sub(r"1\.73\s*m\s*2\b", "1.73 m²", text)
    return text.strip()


def fix_kdigo_symbols(text: str) -> str:
    """KDIGO PDF encodes ≥ as '‡', bullets as U+0003, and splits the m² superscript."""
    text = text.replace("‡", "≥").replace("\x03", "•").replace("\x04 C", "°C").replace("\x04", "°").replace("\x05", "−")
    text = re.sub(r"(\(\d[A-D]\)):\s*2\s+(?=•)", r"\1: ", text)   # stray superscript '2' before a list
    text = re.sub(r"ml/\s+min", "ml/min", text)
    text = text.replace("moderately-toseverely", "moderately-to-severely")   # joined by pdftotext itself
    text = re.sub(r"1\.73 m(?![²\w])", "1.73 m²", text)
    return text


def fix_ada_symbols(text: str) -> str:
    """ADA PDFs encode ≥ as '$' and ≤ as '#' in their font."""
    text = re.sub(r"\$\s?(?=\d)", "≥", text)
    text = re.sub(r"#\s?(?=\d)", "≤", text)
    return text


# --------------------------------------------------------------------------- #
# KDIGO 2024 — "Recommendation x.x.x: ... (1B)." / "Practice Point x.x.x.x: ..."
# The summary near the front lists every rec once with full-width lines; the
# chapter text repeats them. We keep the first occurrence of each ID.
# --------------------------------------------------------------------------- #
KDIGO_HDR = re.compile(r"^(Recommendation|Practice Point) (\d+(?:\.\d+)+):\s*(.*)$")
KDIGO_GRADE = re.compile(r"\((\d)([A-D])\)\.?\s*$")
KDIGO_GRADE_ANY = re.compile(r"\((\d)([A-D])\)")
KDIGO_SECTION = re.compile(r"^(?:Chapter \d+: .+|\d+\.\d+(?:\.\d+)? [A-Z].+)$")
KDIGO_SUBHEAD = re.compile(r"^(Special considerations|Pediatric considerations|Key information|Rationale|"
                           r"Balance of benefits and harms|Values and preferences|Resource use and costs|"
                           r"Considerations for implementation|Certainty of evidence)\.?$", re.I)
KDIGO_NOISE = re.compile(r"^(S\d{2,3}|Kidney International \(2024\).*|www\.kidney-international\.org|"
                         r"Kidney International.*Suppl.*|summary of recommendation statements)$", re.I)


def parse_kdigo(pages: list[str]) -> list[Rec]:
    recs: dict[str, Rec] = {}
    cur: Rec | None = None
    buf: list[str] = []
    section = ""

    def flush():
        nonlocal cur, buf
        if cur is None:
            return
        cur.text = fix_kdigo_symbols(clean("\n".join(buf)))
        m = KDIGO_GRADE_ANY.search(cur.text)
        if m:
            cur.strength, cur.evidence, cur.grade_raw = m.group(1), m.group(2), m.group(1) + m.group(2)
        elif cur.kind == "recommendation":
            cur.warnings.append("no grade found")
        if cur.local_id not in recs:          # first occurrence = summary version
            recs[cur.local_id] = cur
        cur, buf = None, []

    for pno, line in numbered_lines(pages):
        s = line.strip()
        if KDIGO_NOISE.match(s):
            continue
        m = KDIGO_HDR.match(s)
        if m:
            flush()
            kind = "recommendation" if m.group(1) == "Recommendation" else "practice_point"
            lid = ("R" if kind == "recommendation" else "PP") + m.group(2)
            cur = Rec(id=f"kdigo_2024:{lid}", source="kdigo_2024", local_id=lid,
                      kind=kind, text="", section=section, page=pno)
            buf = [m.group(3)]
            if KDIGO_GRADE.search(m.group(3)):
                flush()
            continue
        if KDIGO_SECTION.match(s) and len(s) < 120:
            flush()
            section = s
            continue
        if KDIGO_SUBHEAD.match(s.replace("\ufb01", "fi")):    # rationale sub-heading ends a statement
            flush()
            continue
        if cur is not None:
            if not s:                       # blank line ends a practice point; recs run to their grade
                if cur.kind == "practice_point":
                    flush()
                continue
            buf.append(s)
            if cur.kind == "recommendation" and KDIGO_GRADE.search(s):
                flush()
    flush()
    return list(recs.values())


# --------------------------------------------------------------------------- #
# ADA Standards of Care, Section 11 — "11.5a ... A"
# Recommendations sit at the start of the section, before "EPIDEMIOLOGY".
# The grade is a single capital letter A–E at the end; some recs carry two
# grades (11.4a: "... B and is strongly recommended ... A").
# --------------------------------------------------------------------------- #
ADA_HDR = re.compile(r"^(11\.\d+[a-d]?) (.*)$")
ADA_END = re.compile(r"(?:^|[\s.)\]])([A-E])\.?\s*$")
ADA_MIDGRADE = re.compile(r"(?<=[.)\]]) ([A-E])(?= (?:and |For |In |To ))")
ADA_SKIP_BLOCKS = [  # (start, end) regexes for interleaved non-rec text
    (re.compile(r"^\*A complete list of members"), re.compile(r"journals/pages/license\.?$")),
    (re.compile(r"^Albuminuria categories$"), re.compile(r"adapted from de Boer et al\. \(1\)\.$")),
    (re.compile(r"^Figure 11\.\d"), re.compile(r"(Adapted|Reprinted).*de Boer et al\. \(1\)\.$")),
]
ADA_NOISE = re.compile(r"^(S\d{3}|S\d{3} Chronic Kidney Disease.*|Chronic Kidney Disease and Risk Management.*|diabetesjournals\.org/care.*|"
                       r"Diabetes Care Volume.*|Recommendations|CHRONIC KIDNEY DISEASE)$")


def parse_ada(pages: list[str], source: str) -> list[Rec]:
    recs: list[Rec] = []
    cur: Rec | None = None
    buf: list[str] = []
    section = ""
    skip_end: re.Pattern | None = None

    def flush():
        nonlocal cur, buf
        if cur is None:
            return
        text = fix_ada_symbols(clean("\n".join(buf)))
        grades = ADA_MIDGRADE.findall(text)
        end = ADA_END.search(text)
        if end:
            grades.append(end.group(1))
            text = text[: end.start(1)].rstrip()
        else:
            cur.warnings.append("no grade found")
        text = ADA_MIDGRADE.sub("", text)
        cur.text = text
        if grades:
            cur.grade_raw = "/".join(grades)
            cur.evidence = max(grades)          # weakest (latest letter) grade applies to the whole rec
        recs.append(cur)
        cur, buf = None, []

    for pno, line in numbered_lines(pages):
        s = line.strip()
        if s.startswith("EPIDEMIOLOGY OF"):
            break
        if skip_end is not None:
            if skip_end.search(s):
                skip_end = None
            continue
        hit = next((e for st, e in ADA_SKIP_BLOCKS if st.search(s)), None)
        if hit is not None:
            skip_end = hit
            continue
        if ADA_NOISE.match(s) or not s:
            continue
        if s in ("Screening", "Treatment"):
            flush()
            section = s
            continue
        m = ADA_HDR.match(s)
        if m:
            flush()
            cur = Rec(id=f"{source}:{m.group(1)}", source=source, local_id=m.group(1),
                      kind="recommendation", text="", section=section, page=pno)
            buf = [m.group(2)]
        elif cur is not None:
            buf.append(s)
    flush()
    return recs


# --------------------------------------------------------------------------- #
# NICE NG203 — rec number alone on a line ("1.6.7"), text below, ending with a
# year tag "[2021]" / "[2008, amended 2014]". Technology-appraisal recs have
# no year tag. "Why the committee..." boxes are rationale, not recs.
# --------------------------------------------------------------------------- #
NICE_ID = re.compile(r"^(1\.\d+\.\d+)$")
NICE_YEAR = re.compile(r"\[(\d{4}(?:, amended \d{4})?)\]")
NICE_SECTION = re.compile(r"^(1\.\d+) ([A-Z].+)$")
NICE_STOP = re.compile(r"^(Why the committee|How (this|the) .*might affect practice|Recommendations for research|"
                       r"Terms used in this guideline|For guidance on|For more information|Follow NICE's guideline)")
NICE_NOISE = re.compile(r"^(Chronic kidney disease: assessment and management \(NG203\)|© NICE \d{4}.*|"
                        r".*notice-of-rights\)\.?(Page \d+ of)?|Page \d+ of|\d+)$")


def nice_strength(text: str) -> str:
    t = text.lower()
    if "technology appraisal guidance" in t:
        return "TA"
    if t.startswith(("consider", "think about")) or re.match(r"^(for|if|when|in)\b[^.]*,\s*consider", t):
        return "conditional"
    return "strong"   # offer / do not offer / measure / refer / use / should ...


def parse_nice(pages: list[str]) -> list[Rec]:
    recs: list[Rec] = []
    cur: Rec | None = None
    buf: list[str] = []
    section = ""
    started = False

    def flush():
        nonlocal cur, buf
        if cur is None:
            return
        text = clean("\n".join(buf))
        m = NICE_YEAR.search(text)
        if m:
            cur.year_tag, cur.grade_raw = m.group(1), f"[{m.group(1)}]"
            text = text[: m.start()].rstrip()
        else:   # untagged (TA) recs run into the next sub-heading; trim it
            ta = list(re.finditer(r"\(TA\d+, \d{4}\)\.?", text))
            if ta:
                text = text[: ta[-1].end()]
        cur.text = text
        cur.strength = nice_strength(text)
        if not m and cur.strength != "TA":
            cur.warnings.append("no year tag")
        recs.append(cur)
        cur, buf = None, []

    for pno, line in numbered_lines(pages):
        s = line.strip()
        if s == "Recommendations" and not started:
            started = True
            continue
        if not started or NICE_NOISE.match(s):
            continue
        if s.startswith("Recommendations for research"):
            break
        m = NICE_SECTION.match(s)
        if m:
            flush()
            section = s
            continue
        m = NICE_ID.match(s)
        if m:
            flush()
            cur = Rec(id=f"nice_ng203:{m.group(1)}", source="nice_ng203", local_id=m.group(1),
                      kind="recommendation", text="", section=section, page=pno)
            continue
        if cur is None:
            continue
        if NICE_STOP.match(s):
            flush()
            continue
        if s:
            buf.append(s)
            if NICE_YEAR.search(clean("\n".join(buf[-2:]))):
                flush()
    flush()
    return recs


# --------------------------------------------------------------------------- #
# UKKA 2023 — Tables 2 (Use) and 3 (Implementation) list every rec once with
# its grade, so we parse those from the -layout text instead of the body.
# Rows: "<n>   <text ...>   <grade>", continuation lines indented, ALL-CAPS
# sub-headings ("PEOPLE WITH TYPE 2 DM", "DIABETIC KETOACIDOSIS", ...).
# --------------------------------------------------------------------------- #
UKKA_TABLE_START = re.compile(r"^Table [23] (Summary of Recommendations|\(continued\))")
UKKA_ROW = re.compile(r"^(\d)\s{2,}(\S.*?)(?:\s+(\d[A-D]|-))?\s*$")
UKKA_CAPS = re.compile(r"^[A-Z0-9 ,()\-’']{6,}$")


def _ukka_slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def parse_ukka(pages: list[str]) -> list[Rec]:
    """Table footnotes (a: exclusions, b: PCR equivalence) are appended to the recs
    that carry the marker, because they change who the recommendation applies to."""
    recs: list[Rec] = []
    footnotes: dict[str, str] = {}
    marked: dict[int, set[str]] = {}
    want_note: str | None = None
    in_table = False
    group, sub = "", ""
    cur: Rec | None = None
    buf: list[str] = []

    def flush():
        nonlocal cur, buf
        if cur is None:
            return
        text = clean("\n".join(buf))
        marks = set()
        if re.search(r"(disease),a\b", text):                     # footnote markers a / b
            marks.add("a")
        if re.search(r"(mg/mmol)b\b", text):
            marks.add("b")
        text = re.sub(r"(disease),a\b", r"\1,", text)
        text = re.sub(r"(mg/mmol)b\b", r"\1", text)
        cur.text = text
        if marks:
            marked[len(recs)] = marks
        if cur.grade_raw and cur.grade_raw != "-":
            cur.strength, cur.evidence = cur.grade_raw[0], cur.grade_raw[1]
        else:
            cur.warnings.append("no grade (statement of insufficient evidence)")
        recs.append(cur)
        cur, buf = None, []

    for pno, line in numbered_lines(pdf_pages_cache["ukka_layout"]):
        raw = line.replace("\u200b", "")
        s = raw.strip()
        if want_note and s:                               # text of a table footnote
            footnotes.setdefault(want_note, clean(s))
            want_note = None
            continue
        if re.match(r"^[ab]$", s) and footnotes and s not in footnotes:   # next footnote in the list
            want_note = s
            continue
        if UKKA_TABLE_START.match(s):
            in_table = True
            continue
        if not in_table:
            continue
        if s.startswith(("Roddick et al.", "Table 4")) or re.match(r"^[ab]$", s):
            flush()
            in_table = False
            if re.match(r"^[ab]$", s):
                want_note = s
            continue
        if not s:
            continue
        if s.startswith("RECOMMENDATIONS FOR"):
            flush()
            group = "use" if "USE" in s else "implementation"
            continue
        head = re.sub(r"\s*Grade$", "", s).strip()
        if UKKA_CAPS.match(re.sub(r"\(.*?\)", "", head)) and not raw.startswith(s):   # indented caps heading
            flush()
            sub = head
            continue
        m = UKKA_ROW.match(raw)
        if m and raw.startswith(m.group(1)):
            flush()
            lid = f"{group}.{_ukka_slug(sub)}.{m.group(1)}"
            cur = Rec(id=f"ukka_2023:{lid}", source="ukka_2023", local_id=lid, kind="recommendation",
                      text="", section=f"{group}: {sub.capitalize()}", page=pno, grade_raw=m.group(3))
            buf = [m.group(2)]
            continue
        if cur is not None:
            if re.search(r"\S\s{6,}\S", s):                     # two-column body text: table is over
                flush()
                in_table = False
                continue
            buf.append(s)
    flush()
    for i, marks in marked.items():
        for m in sorted(marks):
            if m in footnotes:
                recs[i].text += f" [Footnote {m}: {footnotes[m]}]"
            else:
                recs[i].warnings.append(f"footnote {m} not found")
    return recs


pdf_pages_cache: dict[str, list[str]] = {}


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def parse_source(key: str) -> list[Rec]:
    pdf = find_pdf(SOURCES[key]["file"])
    if key == "kdigo_2024":
        return parse_kdigo(pdf_pages(pdf))
    if key.startswith("ada_"):
        return parse_ada(pdf_pages(pdf), key)
    if key == "nice_ng203":
        return parse_nice(pdf_pages(pdf))
    if key == "ukka_2023":
        pdf_pages_cache["ukka_layout"] = pdf_pages(pdf, layout=True)
        return parse_ukka(pdf_pages_cache["ukka_layout"])
    raise KeyError(key)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):              # Windows consoles default to cp1252
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=SOURCES)
    args = ap.parse_args()

    keys = [args.source] if args.source else list(SOURCES)
    all_recs: list[Rec] = []
    for key in keys:
        recs = parse_source(key)
        all_recs.extend(recs)
        n_rec = sum(r.kind == "recommendation" for r in recs)
        n_pp = sum(r.kind == "practice_point" for r in recs)
        n_warn = sum(bool(r.warnings) for r in recs)
        print(f"{key:12s} {len(recs):4d} records ({n_rec} recs, {n_pp} practice points), {n_warn} with warnings")

    if args.source:
        for r in all_recs:
            flag = f"  !! {r.warnings}" if r.warnings else ""
            print(f"\n[{r.local_id}] p{r.page} {r.grade_raw or ''} | {r.section}{flag}\n  {r.text}")
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="\n") as f:
        for r in all_recs:
            f.write(json.dumps(asdict(r), ensure_ascii=False) + "\n")
    meta = {k: {kk: vv for kk, vv in v.items() if kk != "file"} for k, v in SOURCES.items()}
    (OUT.parent / "sources.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nWrote {len(all_recs)} records to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()