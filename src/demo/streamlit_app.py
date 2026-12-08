"""
streamlit_app.py — demo of the four systems on the CKD guideline question set.

    streamlit run src/demo/streamlit_app.py

Pick a system in the sidebar (B1 LLM only, B2 RAG, B3 knowledge graph without questions, B4 knowledge
graph with clarifying questions), pick one of the two demo questions or type your own, press Ask.
B4 may ask a clarifying question: type the reply in the chat box and it carries on exactly as in the
evaluation (the reply is read, the whole pipeline runs again, it asks at most twice, then answers).

Needs Ollama running with the model in .env (default qwen2.5:7b), data/processed/kg.json and data/index.
Location: <project>/src/demo/streamlit_app.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("engine", "baselines", "ingest", "kg", "eval")]

SYSTEMS = {
    "B1 — LLM only": "llm_only",
    "B2 — RAG (retrieval + LLM)": "rag",
    "B3 — Knowledge graph, no clarification": "no_ask",
    "B4 — Knowledge graph + clarifying questions (ours)": "ours",
}
# dev-set questions (not benchmark questions)
DEMO_QUESTIONS = {
    "Example 1 — answerable directly (DEV_06)":
        "An adult with CKD (eGFR 55), no diabetes and normal blood pressure has an ACR of 85 mg/mmol. "
        "Should an ACE inhibitor be started, and is a referral needed?",
    "Example 2 — needs clarification (DEV_09)":
        "A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, ACR 40 mg/mmol) — should she start "
        "an SGLT2 inhibitor?",
    "Write my own question": "",
}

st.set_page_config(page_title="CKD guideline assistant", layout="wide")


# --------------------------------------------------------------------------- #
# Heavy objects, loaded once per server
# --------------------------------------------------------------------------- #
@st.cache_resource(show_spinner="Loading the model client…")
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


# --------------------------------------------------------------------------- #
# State
# --------------------------------------------------------------------------- #
def reset() -> None:
    st.session_state.messages = []        # [{"role": "user"|"assistant", "text": str, "result": dict|None}]
    st.session_state.session = None       # app.Session of B3/B4 while a dialogue is open
    st.session_state.waiting = False      # B4 asked a question and waits for the reply


if "messages" not in st.session_state:
    reset()


def add(role: str, text: str, result: dict | None = None) -> None:
    st.session_state.messages.append({"role": role, "text": text, "result": result})


def handle(res: dict) -> None:
    """Show a pipeline turn: a clarifying question (wait for the reply) or the final answer."""
    if res["type"] == "question":
        add("assistant", res["question"], {"kind": "question", "ask": res.get("ask", []), "turn": res.get("turn")})
        st.session_state.waiting = True
    else:
        evidence = ""
        s = st.session_state.session
        if s is not None:
            steps = [e for e in s.log if e.get("event") == "step" and e.get("evidence")]
            evidence = steps[-1]["evidence"] if steps else ""
        add("assistant", res.get("answer", ""), {"kind": "answer", **res, "evidence": evidence})
        st.session_state.waiting = False


def run_query(system: str, query: str) -> None:
    reset()
    add("user", query)
    llm = get_llm()
    if system == "llm_only":
        import llm_only
        handle(llm_only.answer(llm, query))
    elif system == "rag":
        import rag
        handle(rag.answer(llm, get_retriever(), query))
    else:
        import app
        s = app.Session(llm, get_graph(), get_retriever(), ask=(system == "ours"))
        st.session_state.session = s
        handle(s.start(query))


def run_reply(text: str) -> None:
    add("user", text)
    handle(st.session_state.session.reply(text))


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #
def show_details(r: dict) -> None:
    if r.get("insufficient_evidence"):
        st.warning("The system judged that the guidelines do not answer this question.")
    if r.get("sources"):
        with st.expander(f"Sources ({len(r['sources'])})"):
            st.markdown("\n".join(f"- {x}" for x in r["sources"]))
    if r.get("trace"):
        with st.expander("Why — decision trace (generated from the knowledge graph)"):
            st.code(r["trace"], language=None)
    if r.get("branches"):
        with st.expander("Outcome for each possible answer (facts still unknown)"):
            for b in r["branches"]:
                st.markdown("**If " + " or ".join(b.get("labels", [])) + "**")
                st.markdown("\n".join(f"- {a}" for a in b.get("applies", [])))
    if r.get("facts"):
        with st.expander("Patient facts the system read from the dialogue"):
            st.json(r["facts"])
    if r.get("evidence"):
        with st.expander("Evidence pack given to the LLM"):
            st.code(r["evidence"], language=None)


def show_messages() -> None:
    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            r = m["result"] or {}
            if r.get("kind") == "question":
                st.markdown(f"**Clarifying question {r.get('turn') or ''}:** {m['text']}")
                if r.get("ask"):
                    st.caption("asks about: " + ", ".join(r["ask"]))
            else:
                st.markdown(m["text"] or "_(no answer)_")
                if r.get("kind") == "answer":
                    show_details(r)


# --------------------------------------------------------------------------- #
# Page
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.header("Settings")
    label = st.radio("System", list(SYSTEMS), index=3)
    system = SYSTEMS[label]
    st.divider()
    preset = st.selectbox("Question", list(DEMO_QUESTIONS))
    if st.button("New conversation", use_container_width=True):
        reset()
        st.rerun()
    st.caption("Model: local Ollama (see .env). Answers take 20–120 s on a laptop GPU. "
               "Research prototype — not for clinical use.")

st.title("CKD guideline assistant")
st.caption("KDIGO 2024 · NICE NG203 · ADA 2024/2025 · UKKA 2023 — " + label)

query = st.text_area("Clinical question", value=DEMO_QUESTIONS[preset], height=90,
                     key=f"q_{preset}", placeholder="Type a question about a patient with CKD…")
if st.button("Ask", type="primary", disabled=not query.strip()):
    with st.spinner("Thinking… (extracting facts, querying the guidelines, writing the answer)"):
        run_query(system, query.strip())

show_messages()

if st.session_state.waiting:
    reply = st.chat_input("Answer the clarifying question (or say you don't know)…")
    if reply:
        with st.spinner("Reading your reply and re-running the pipeline…"):
            run_reply(reply)
        st.rerun()