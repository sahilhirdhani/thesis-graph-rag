"""
streamlit_app.py — demo of the CKD guideline assistant and its baselines.

    streamlit run src/demo/streamlit_app.py

Tabs
  Assistant        one system at a time (default B4). B4 may ask a clarifying question: answer it with a
                   suggested reply, "I don't know", or your own words; it carries on exactly as in the
                   evaluation (reply read, pipeline re-run, at most two questions, then the answer).
  Compare systems  the same question through B1, B2 and B3 side by side (they never ask), plus B4's first
                   move — shows what the graph and clarification add.
  About            how it works and the held-out results.

Needs Ollama running with the model in .env (default qwen2.5:7b), data/processed/kg.json and data/index.
Location: <project>/src/demo/streamlit_app.py
"""
from __future__ import annotations

import html
import re
import sys
import time
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("engine", "baselines", "ingest", "kg", "eval")]

SYSTEMS = {
    "llm_only": ("B1", "LLM only", "The model answers from its training. No retrieval, no rules."),
    "rag": ("B2", "RAG", "Retrieves guideline passages and lets the model answer from them."),
    "no_ask": ("B3", "Knowledge graph", "Evaluates explicit guideline rules against the question; never asks."),
    "ours": ("B4", "Knowledge graph + clarification", "Like B3, but asks when a missing fact would change the recommendation."),
}
DEMO_QUESTIONS = {    # dev-set questions (not benchmark questions)
    "Answerable directly — ACE inhibitor & referral":
        "An adult with CKD (eGFR 55), no diabetes and normal blood pressure has an ACR of 85 mg/mmol. "
        "Should an ACE inhibitor be started, and is a referral needed?",
    "Needs clarification — SGLT2 inhibitor in a young woman":
        "A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, ACR 40 mg/mmol) — should she start "
        "an SGLT2 inhibitor?",
    "Write my own question": "",
}
DONT_KNOW = "I don't know; no further information is available."
GUIDELINE_COLORS = {"KDIGO": "#2563eb", "NICE": "#7c3aed", "ADA": "#dc2626", "UKKA": "#059669"}

st.set_page_config(page_title="CKD Guideline Assistant", page_icon="🩺", layout="wide",
                   initial_sidebar_state="expanded")

# --------------------------------------------------------------------------- #
# Style (works in light and dark theme: translucent colours only)
# --------------------------------------------------------------------------- #
st.markdown("""
<style>
.block-container {padding-top: 1.6rem; max-width: 1250px;}
.hero {padding: 1.2rem 1.4rem; border-radius: 16px; margin-bottom: 1rem;
       background: linear-gradient(135deg, rgba(37,99,235,.14), rgba(5,150,105,.12));
       border: 1px solid rgba(127,127,127,.18);}
.hero h1 {font-size: 1.75rem; margin: 0 0 .25rem 0;}
.hero p {margin: 0; opacity: .8;}
.pill {display: inline-block; padding: .14rem .6rem; border-radius: 999px; font-size: .78rem; font-weight: 600;
       margin: .12rem .25rem .12rem 0; border: 1px solid rgba(127,127,127,.25);}
.sys-badge {display:inline-block; font-weight:700; font-size:.8rem; padding:.1rem .5rem; border-radius:6px;
            background: rgba(37,99,235,.15); color: #3b82f6; margin-right:.4rem;}
.card {border: 1px solid rgba(127,127,127,.22); border-radius: 14px; padding: 1rem 1.1rem; margin: .4rem 0 .8rem 0;
       background: rgba(127,127,127,.04);}
.qcard {border-left: 4px solid #f59e0b; background: rgba(245,158,11,.08);}
.acard {border-left: 4px solid #10b981; background: rgba(16,185,129,.06);}
.wcard {border-left: 4px solid #ef4444; background: rgba(239,68,68,.07);}
.label {font-size: .74rem; text-transform: uppercase; letter-spacing: .06em; opacity: .65; font-weight: 700;}
.fact {display:inline-block; padding:.16rem .55rem; margin:.15rem .3rem .15rem 0; border-radius:8px; font-size:.82rem;
       background: rgba(127,127,127,.12); font-family: ui-monospace, monospace;}
.src {display:inline-block; padding:.18rem .55rem; margin:.15rem .3rem .15rem 0; border-radius:8px; font-size:.8rem;
      border:1px solid rgba(127,127,127,.25);}
.tr {padding:.45rem .6rem; font-weight:500; border-radius:8px; margin:.25rem 0; font-size:.86rem; line-height:1.35;}
.tr small {display:block; opacity:.75; margin-top:.15rem;}
.tr-yes {background: rgba(16,185,129,.10); border-left: 3px solid #10b981;}
.tr-if  {background: rgba(245,158,11,.10); border-left: 3px solid #f59e0b;}
.tr-no  {background: rgba(127,127,127,.08); border-left: 3px solid rgba(127,127,127,.5); opacity:.8;}
.tr-info{background: rgba(37,99,235,.08); border-left: 3px solid #3b82f6;}
.step {display:inline-block; font-size:.78rem; padding:.15rem .5rem; border-radius:6px; margin-right:.3rem;
       background: rgba(127,127,127,.12);}
.answer {font-size: 1.02rem; line-height: 1.6; margin-top: .45rem;}
.answer p {margin: 0 0 .6rem 0;} .answer ul {margin: .2rem 0 .6rem 1.1rem;}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------------------------------- #
# Heavy objects, loaded once per server
# --------------------------------------------------------------------------- #
@st.cache_resource(show_spinner="Connecting to the local LLM…")
def get_llm():
    from llm import Ollama
    return Ollama(num_ctx=8192, timeout=900)


@st.cache_resource(show_spinner="Loading the knowledge graph…")
def get_graph():
    import evaluator as E
    return E.Graph()


@st.cache_resource(show_spinner="Loading the retrieval index…")
def get_retriever():
    from build_index import Retriever
    return Retriever()


def run_system(system: str, query: str):
    """One system on one question -> (session or None, first result, seconds)."""
    t0 = time.time()
    llm = get_llm()
    if system == "llm_only":
        import llm_only
        return None, llm_only.answer(llm, query), time.time() - t0
    if system == "rag":
        import rag
        return None, rag.answer(llm, get_retriever(), query), time.time() - t0
    import app
    s = app.Session(llm, get_graph(), get_retriever(), ask=(system == "ours"))
    return s, s.start(query), time.time() - t0


# --------------------------------------------------------------------------- #
# Rendering helpers
# --------------------------------------------------------------------------- #
def esc(x) -> str:
    return html.escape(str(x))


def guideline_of(source: str) -> str:
    for g in GUIDELINE_COLORS:
        if source.upper().startswith(g):
            return g
    return "Other"


def md_to_html(text: str) -> str:
    """The answer's light markdown (bold, italics, paragraphs, bullet lines) as safe HTML for the card."""
    out = []
    for para in re.split(r"\n\s*\n", text.strip()):
        lines = [esc(l) for l in para.splitlines()]
        lines = [re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", l) for l in lines]
        lines = [re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", l) for l in lines]
        if all(re.match(r"^\s*[-•]\s", l) for l in lines):
            items = [re.sub(r"^\s*[-•]\s", "", l) for l in lines]
            out.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")
        else:
            out.append("<p>" + "<br>".join(lines) + "</p>")
    return "".join(out)


def render_sources(sources: list[str]) -> None:
    groups: dict[str, list[str]] = {}
    for s in sources:
        groups.setdefault(guideline_of(s), []).append(s)
    for g, items in groups.items():
        color = GUIDELINE_COLORS.get(g, "#6b7280")
        chips = "".join(f'<span class="src" style="border-color:{color}66">{esc(i)}</span>' for i in items)
        st.markdown(f'<div><span class="pill" style="background:{color}22;color:{color}">{esc(g)}</span>{chips}</div>',
                    unsafe_allow_html=True)


def render_trace(trace: str) -> None:
    """Decision trace (generated by code) as colour-coded rows."""
    items, cur = [], None
    for line in trace.splitlines():
        if line.startswith("•"):
            cur = [line[1:].strip(), []]
            items.append(cur)
        elif cur is not None and line.strip():
            cur[1].append(line.strip())
    out = []
    for head, subs in items:
        body = " · ".join(subs)
        if head.startswith("Does NOT apply"):
            cls, head = "tr-no", "✗ " + head.replace("Does NOT apply:", "Does not apply:")
        elif head.startswith(("Not known", "Caveat", "Exception")) or "not known yet" in body or "not checkable" in body:
            cls, head = ("tr-info" if head.startswith(("Caveat", "Exception")) else "tr-if"), "? " + head
        else:
            cls, head = "tr-yes", "✓ " + head
        out.append(f'<div class="tr {cls}">{esc(head)}{f"<small>{esc(body)}</small>" if body else ""}</div>')
    st.markdown("".join(out) or "<i>No trace.</i>", unsafe_allow_html=True)


def render_facts(facts: dict) -> None:
    chips = "".join(f'<span class="fact">{esc(k)} = {esc(v)}</span>' for k, v in facts.items())
    st.markdown(chips or "<i>none</i>", unsafe_allow_html=True)


def render_answer(r: dict, secs: float | None = None, evidence: str = "", compact: bool = False) -> None:
    warn = r.get("insufficient_evidence")
    meta = []
    if secs is not None:
        meta.append(f"{secs:.0f} s")
    if r.get("questions_asked"):
        meta.append(f"{r['questions_asked']} clarifying question{'s' if r['questions_asked'] > 1 else ''}")
    if r.get("sources"):
        meta.append(f"{len(r['sources'])} sources")
    st.markdown(f'<div class="card {"wcard" if warn else "acard"}"><div class="label">'
                f'{"Not answerable from the guidelines" if warn else "Answer"}'
                f'{" · " + " · ".join(meta) if meta else ""}</div>'
                f'<div class="answer">{md_to_html(r.get("answer") or "(no answer)")}</div></div>',
                unsafe_allow_html=True)
    if compact:
        if r.get("sources"):
            with st.expander(f"Sources ({len(r['sources'])})"):
                render_sources(r["sources"])
        return
    tabs = [t for t, ok in (("Decision trace", bool(r.get("trace"))), ("Sources", bool(r.get("sources"))),
                            ("If unknown facts were…", bool(r.get("branches"))), ("Facts read", bool(r.get("facts"))),
                            ("Evidence pack", bool(evidence))) if ok]
    if not tabs:
        return
    for name, tab in zip(tabs, st.tabs(tabs)):
        with tab:
            if name == "Decision trace":
                st.caption("Generated by code from the knowledge graph — not written by the LLM. "
                           "✓ applies · ? depends on a fact not known yet · ✗ ruled out by a stated fact")
                render_trace(r["trace"])
            elif name == "Sources":
                render_sources(r["sources"])
            elif name == "If unknown facts were…":
                st.caption("The clinician could not say; what each possible answer would lead to.")
                for b in r["branches"]:
                    st.markdown("**If " + " or ".join(b.get("labels", [])) + "**")
                    st.markdown("\n".join(f"- {a}" for a in b.get("applies", [])))
            elif name == "Facts read":
                st.caption("Patient facts extracted from the question and replies (mapped to the clinical vocabulary).")
                render_facts(r["facts"])
            elif name == "Evidence pack":
                st.caption("Exactly what the LLM was given to write the answer.")
                st.code(evidence, language=None)


# --------------------------------------------------------------------------- #
# Assistant tab state
# --------------------------------------------------------------------------- #
def reset() -> None:
    st.session_state.messages = []
    st.session_state.session = None
    st.session_state.waiting = False


if "messages" not in st.session_state:
    reset()


def handle(res: dict, secs: float) -> None:
    s = st.session_state.session
    if res["type"] == "question":
        st.session_state.messages.append({"role": "assistant", "kind": "question", "text": res["question"],
                                          "ask": res.get("ask", []), "turn": res.get("turn"), "secs": secs})
        st.session_state.waiting = True
    else:
        evidence = ""
        if s is not None:
            steps = [e for e in s.log if e.get("event") == "step" and e.get("evidence")]
            evidence = steps[-1]["evidence"] if steps else ""
        st.session_state.messages.append({"role": "assistant", "kind": "answer", "result": res, "secs": secs,
                                          "evidence": evidence})
        st.session_state.waiting = False


def suggested_replies() -> list[str]:
    """For a question about one yes/no or category fact: ready-made replies (clinician sentences)."""
    s = st.session_state.session
    last = st.session_state.messages[-1] if st.session_state.messages else {}
    if s is None or last.get("kind") != "question" or len(last.get("ask", [])) != 1:
        return []
    try:
        import simulated_user as SU
        var = last["ask"][0]
        return [SU.statement(var, val) for _, val in s.options(var)][:4]
    except Exception:          # noqa: BLE001 — suggestions are optional
        return []


def send_reply(text: str) -> None:
    st.session_state.messages.append({"role": "user", "kind": "reply", "text": text})
    t0 = time.time()
    with st.status("Reading your reply and re-running the pipeline…", expanded=False) as stt:
        res = st.session_state.session.reply(text)
        stt.update(label="Done", state="complete")
    handle(res, time.time() - t0)


# --------------------------------------------------------------------------- #
# Page
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.markdown("### 🩺 CKD Guideline Assistant")
    st.caption("GraphRAG with clarifying questions")
    system = st.radio("System", list(SYSTEMS), index=3,
                      format_func=lambda k: f"{SYSTEMS[k][0]} · {SYSTEMS[k][1]}")
    st.info(SYSTEMS[system][2])
    st.divider()
    preset = st.selectbox("Example question", list(DEMO_QUESTIONS))
    if st.button("↺  New conversation", use_container_width=True):
        reset()
        st.rerun()
    st.divider()
    st.markdown("**Guidelines**")
    st.markdown("".join(f'<span class="pill" style="background:{c}22;color:{c}">{g}</span>'
                        for g, c in GUIDELINE_COLORS.items()), unsafe_allow_html=True)
    st.caption("KDIGO 2024 · NICE NG203 · ADA 2024/2025 · UKKA 2023")
    st.caption("Local LLM via Ollama (Qwen2.5-7B). Answers take ~20–120 s. "
               "**Research prototype — not for clinical use.**")

st.markdown("""<div class="hero"><h1>🩺 CKD Guideline Assistant</h1>
<p>Answers chronic kidney disease questions from four clinical guidelines — and asks when the answer depends on
something you haven't said.</p></div>""", unsafe_allow_html=True)

tab_chat, tab_cmp, tab_about = st.tabs(["💬 Assistant", "⚖️ Compare systems", "ℹ️ About"])

# ---------------------------------------------------------------- Assistant
with tab_chat:
    b, name, _ = SYSTEMS[system]
    st.markdown(f'<span class="sys-badge">{b}</span><b>{esc(name)}</b>', unsafe_allow_html=True)
    query = st.text_area("Clinical question", value=DEMO_QUESTIONS[preset], height=90, key=f"q_{preset}",
                         placeholder="e.g. Should my patient with CKD G4 on dapagliflozin continue it?",
                         label_visibility="collapsed")
    if st.button("Ask", type="primary", disabled=not query.strip(), key="ask"):
        reset()
        st.session_state.messages.append({"role": "user", "kind": "query", "text": query.strip()})
        with st.status("Working…", expanded=True) as stt:
            if system in ("no_ask", "ours"):
                st.markdown('<span class="step">1 · read facts</span><span class="step">2 · retrieve</span>'
                            '<span class="step">3 · evaluate rules</span><span class="step">4 · plan</span>'
                            '<span class="step">5 · answer / ask</span>', unsafe_allow_html=True)
            s, res, secs = run_system(system, query.strip())
            st.session_state.session = s
            stt.update(label=f"Done in {secs:.0f} s", state="complete", expanded=False)
        handle(res, secs)

    for m in st.session_state.messages:
        with st.chat_message(m["role"], avatar="🧑‍⚕️" if m["role"] == "user" else "🩺"):
            if m["kind"] in ("query", "reply"):
                st.markdown(m["text"])
            elif m["kind"] == "question":
                asks = "".join(f'<span class="fact">{esc(a)}</span>' for a in m.get("ask", []))
                st.markdown(f'<div class="card qcard"><div class="label">Clarifying question {m.get("turn") or ""}'
                            f' · {m["secs"]:.0f} s</div><div style="font-size:1.05rem;margin:.35rem 0">'
                            f'{esc(m["text"])}</div><div>{asks}</div></div>', unsafe_allow_html=True)
            else:
                render_answer(m["result"], m.get("secs"), m.get("evidence", ""))

    if st.session_state.waiting:
        sug = suggested_replies()
        cols = st.columns(len(sug) + 1) if sug else st.columns([1, 3])
        for i, text in enumerate(sug):
            if cols[i].button(text, key=f"sug_{i}_{len(st.session_state.messages)}", use_container_width=True):
                send_reply(text)
                st.rerun()
        if cols[len(sug)].button("🤷  I don't know", key=f"dk_{len(st.session_state.messages)}",
                                 use_container_width=True):
            send_reply(DONT_KNOW)
            st.rerun()
        reply = st.chat_input("Answer the clarifying question in your own words…")
        if reply:
            send_reply(reply)
            st.rerun()

# ---------------------------------------------------------------- Compare
with tab_cmp:
    st.markdown("Run the same question through every system. B1–B3 answer directly; for B4 you see its "
                "**first move** — a clarifying question or an answer (continue the dialogue in the Assistant tab).")
    cq = st.text_area("Question to compare", value=DEMO_QUESTIONS[preset], height=80, key=f"cmp_{preset}",
                      label_visibility="collapsed")
    if st.button("Compare all four", type="primary", disabled=not cq.strip(), key="cmp_go"):
        st.session_state.cmp = {}
        prog = st.progress(0.0, text="Starting…")
        for i, sysk in enumerate(SYSTEMS):
            prog.progress(i / 4, text=f"Running {SYSTEMS[sysk][0]} · {SYSTEMS[sysk][1]}…")
            s, res, secs = run_system(sysk, cq.strip())
            st.session_state.cmp[sysk] = (res, secs)
        prog.progress(1.0, text="Done")
    if st.session_state.get("cmp"):
        cols = st.columns(4)
        for col, (sysk, (res, secs)) in zip(cols, st.session_state.cmp.items()):
            with col:
                b, name, desc = SYSTEMS[sysk]
                st.markdown(f'<span class="sys-badge">{b}</span><b>{esc(name)}</b>', unsafe_allow_html=True)
                st.caption(desc)
                if res["type"] == "question":
                    st.markdown(f'<div class="card qcard"><div class="label">Asks first · {secs:.0f} s</div>'
                                f'<div style="margin-top:.3rem">{esc(res["question"])}</div></div>',
                                unsafe_allow_html=True)
                else:
                    render_answer(res, secs, compact=True)

# ---------------------------------------------------------------- About
with tab_about:
    c1, c2 = st.columns([3, 2])
    with c1:
        st.markdown("#### How it works")
        st.markdown("""
1. **Read the question** — the LLM maps it onto 103 clinical variables (eGFR, ACR, diabetes type, pregnancy…).
2. **Retrieve** — dense retrieval finds the relevant guideline recommendations.
3. **Evaluate rules** — 568 guideline rules (IF conditions THEN action) are checked with three-valued
   logic: *applies*, *ruled out*, or *depends on a missing fact*. Conflicts between guidelines are explicit.
4. **Plan** — if a missing fact would change the recommendation, ask one short question (max two turns).
5. **Answer** — the LLM writes the answer from an evidence pack; the decision trace is generated by code.
""")
        st.markdown("#### The four systems")
        for k, (b, name, desc) in SYSTEMS.items():
            st.markdown(f'<span class="sys-badge">{b}</span><b>{esc(name)}</b> — {esc(desc)}', unsafe_allow_html=True)
    with c2:
        st.markdown("#### Held-out results (48 questions)")
        st.caption("Blind external LLM judge (Gemini), scores 0–2")
        st.markdown("""
| System | Judge | Specific & correct* |
|---|---|---|
| B1 LLM only | 0.58 | 0.00 |
| B2 RAG | 0.83 | 0.04 |
| B3 Knowledge graph | 1.08 | 0.00 |
| **B4 + clarification** | **1.11** | **0.28** |
""")
        st.caption("* questions that depend on a missing fact: one patient-specific recommendation that is also "
                   "fully correct. B4 vs B3: p < 0.001.")
        st.warning("Research prototype (MSc thesis). Not a medical device — not for clinical use.")
