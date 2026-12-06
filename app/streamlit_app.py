from __future__ import annotations

import json
from pathlib import Path
import sys

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.engine.clarifier import re_evaluate_after_answer, run_b5_live
from src.engine.conflict import PatientProfile

EVAL_DIR = ROOT / "data" / "eval_results"

st.set_page_config(page_title="ClarifyKG — Clinical Clarification Engine", layout="wide")
st.title("ClarifyKG: Condition-Aware Clinical Guideline Clarification Engine (B5)")
st.caption("Research prototype for CKD guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023). Not for autonomous medical decisions.")

tab_chat, tab_eval = st.tabs(["Interactive Clarification (B5)", "Saved B5 Evaluation Results"])

with tab_chat:
    with st.sidebar:
        st.header("Partial Patient Profile")
        egfr_val = st.text_input("eGFR (mL/min/1.73m²)", placeholder="Leave blank if unknown")
        uacr_val = st.text_input("uACR (mg/mmol)", placeholder="Leave blank if unknown")
        diabetes_val = st.selectbox("Diabetes Type", ["Unknown", "T2D", "T1D", "none"])
        k_val = st.text_input("Serum Potassium (mmol/L)", placeholder="Leave blank if unknown")
        use_llm = st.checkbox("Use LLM to phrase clarification question", value=False)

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

        profile = PatientProfile(known=known, unknown=unknown)
        with st.spinner("Searching PubMedBERT ChromaDB + Neo4j Knowledge Graph..."):
            result = run_b5_live(query, profile, use_llm=use_llm)
        st.session_state["b5_result"] = result
        st.session_state["b5_profile"] = profile

    if "b5_result" in st.session_state:
        res = st.session_state["b5_result"]
        st.subheader("1. Conflict & Grounding Analysis")
        col1, col2, col3 = st.columns(3)
        col1.metric("Disagreement Type", res.get("disagreement_type") or "Direct / Non-Conflict")
        col2.metric("Best Vector Similarity", f"{res.get('best_similarity', 0.0):.3f}")
        col3.metric("Abstained", "Yes" if res.get("abstained") else "No")
        st.info(res["answer"])

        if res.get("clarification_question"):
            st.subheader("2. Minimal Clarification Question (KG Selected -> LLM Phrased)")
            st.warning(f"**Target Factor (`f*`):** `{res.get('selected_factor')}`  \n**Question:** {res['clarification_question']}")

            ans = st.text_input("Enter Answer for Missing Factor", key="clarify_ans_input")
            if st.button("Re-Evaluate Applicability"):
                re_out = re_evaluate_after_answer(
                    res["competing_recs"],
                    st.session_state["b5_profile"],
                    res["selected_factor"],
                    ans,
                    conflict_type=res.get("disagreement_type") or "Applicability difference",
                )
                st.subheader("3. Post-Clarification Re-Evaluation")
                if re_out["uncertainty_preserved"]:
                    st.warning(re_out["summary"])
                else:
                    st.success(re_out["summary"])

        if res.get("citations"):
            st.subheader("Source Provenance Citations")
            for cit in res["citations"]:
                with st.expander(f"{cit['source_ref']} (p.{cit['page_number']})"):
                    st.write(cit["quote"])

with tab_eval:
    st.subheader("Saved B5 Evaluation Metrics")
    metrics_files = sorted(EVAL_DIR.glob("B5*_metrics.json")) if EVAL_DIR.exists() else []
    if not metrics_files:
        st.info("No B5 evaluation metrics saved yet. Run `python -m src.eval.runner` or B5 evaluation.")
    else:
        chosen = st.selectbox("Select Evaluation Run", [f.name for f in metrics_files])
        data = json.loads((EVAL_DIR / chosen).read_text(encoding="utf-8"))
        st.json(data)
