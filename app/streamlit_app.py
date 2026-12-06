from __future__ import annotations

import json
from pathlib import Path
import sys

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.engine.clarifier import (
    ClarificationSessionState,
    continue_after_clarification,
    run_b5_live,
)
from src.engine.conflict import PatientProfile

EVAL_DIR = ROOT / "data" / "eval_results"

st.set_page_config(page_title="ClarifyKG — Clinical Clarification Engine", layout="wide")
st.title("ClarifyKG: Condition-Aware Clinical Guideline Clarification Engine (B5)")
st.caption("Research prototype for CKD guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023). Not for autonomous medical decisions.")

tab_chat, tab_eval = st.tabs(["Interactive Clarification (B5)", "Saved B5 Evaluation Results"])

with tab_chat:
    with st.sidebar:
        st.header("Optional Patient Profile")
        egfr_val = st.text_input("eGFR (mL/min/1.73m²)", placeholder="Leave blank if unknown")
        uacr_val = st.text_input("uACR (mg/mmol)", placeholder="Leave blank if unknown")
        diabetes_val = st.selectbox("Diabetes Type", ["Unknown", "T2D", "T1D", "none"])
        k_val = st.text_input("Serum Potassium (mmol/L)", placeholder="Leave blank if unknown")
        use_llm = st.checkbox("Use LLM for clarification and grounded synthesis", value=True)

    query = st.text_area(
        "Clinical Guideline Query",
        value="Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?",
        height=90,
    )

    if st.button("Analyze Guidelines (B5)", type="primary"):
        known = {}
        unknown = set()
        if egfr_val.strip():
            known["egfr"] = float(egfr_val)
        else:
            unknown.add("egfr")
        if uacr_val.strip():
            known["uacr"] = float(uacr_val)
        else:
            unknown.add("uacr")
        if diabetes_val != "Unknown":
            known["diabetes_type"] = diabetes_val
        else:
            unknown.add("diabetes_type")
        if k_val.strip():
            known["serum_potassium"] = float(k_val)
        else:
            unknown.add("serum_potassium")

        profile = PatientProfile(known=known, unknown=unknown) if known else None
        with st.spinner("Searching PubMedBERT ChromaDB + Neo4j Knowledge Graph..."):
            result = run_b5_live(query, profile=profile, use_llm=use_llm)
        st.session_state["b5_result"] = result
        st.session_state["b5_clarify_out"] = None

    if "b5_result" in st.session_state:
        res = st.session_state["b5_result"]
        st.subheader("1. Conflict & Grounding Analysis")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Disagreement Type", res.get("disagreement_type") or "Single / Direct")
        col2.metric("Best Vector Similarity", f"{res.get('best_similarity', 0.0):.3f}")
        col3.metric("Probe Sensitivity", f"{res.get('decision_sensitivity_score', 0.0):.3f}")
        col4.metric("Abstained", "Yes" if res.get("abstained") else "No")
        st.info(res["answer"])

        sess_dict = (st.session_state.get("b5_clarify_out") or {}).get("session_state") or res.get("session_state")
        active_q = (st.session_state.get("b5_clarify_out") or {}).get("follow_up_question") or res.get("clarification_question")

        if active_q and sess_dict:
            st.subheader("2. Minimal Clarification Question (KG Info-Gain Selected -> LLM Phrased)")
            st.warning(
                f"**Target Factor (`f*`):** `{sess_dict.get('current_factor')}`  \n"
                f"**Question:** {active_q}"
            )

            ans = st.text_input("Enter Answer for Missing Factor", key="clarify_ans_input")
            if st.button("Submit Answer & Re-Evaluate"):
                sess = ClarificationSessionState(**sess_dict)
                c_out = continue_after_clarification(sess, ans, use_llm=use_llm)
                st.session_state["b5_clarify_out"] = c_out

        if st.session_state.get("b5_clarify_out"):
            c_out = st.session_state["b5_clarify_out"]
            st.subheader("3. Post-Clarification Re-Evaluation")
            if c_out.get("validation_error"):
                st.error(c_out["validation_error"])
            if c_out["uncertainty_preserved"]:
                st.warning(c_out["summary"])
            else:
                st.success(c_out["summary"])

        if res.get("citations"):
            st.subheader("Source Provenance Citations")
            for cit in res["citations"]:
                with st.expander(f"{cit['source_ref']} (p.{cit['page_number']})"):
                    st.write(cit["quote"])

with tab_eval:
    st.subheader("Saved B5 Evaluation Metrics")
    metrics_files = sorted(EVAL_DIR.glob("B5*_metrics.json")) if EVAL_DIR.exists() else []
    if not metrics_files:
        st.info("No B5 evaluation metrics saved yet.")
    else:
        chosen = st.selectbox("Select Evaluation Run", [f.name for f in metrics_files])
        data = json.loads((EVAL_DIR / chosen).read_text(encoding="utf-8"))
        st.json(data)
