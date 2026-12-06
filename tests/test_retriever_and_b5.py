from __future__ import annotations

from fastapi.testclient import TestClient

from app.api import app
from src.engine import clarifier
from src.kg import retriever


def test_retrieval_diagnostics_record_abstain_and_graph_counts(monkeypatch):
    monkeypatch.setattr(retriever, "detect_target_guidelines", lambda query: [])
    monkeypatch.setattr(
        retriever,
        "retrieve_chroma_hits",
        lambda query, top_k=8, guideline_filter=None, use_cache=True: [],
    )
    empty_context = retriever.retrieve_hybrid_context("query", use_cache=False)
    assert empty_context["diagnostics"]["retrieval"]["abstain_reasons"] == ["no_passage_hits"]
    assert empty_context["diagnostics"]["graph"]["recommendation_rows"] == 0

    hit = {
        "passage_id": "p1",
        "parent_passage_id": "",
        "similarity": 0.9,
        "text": "source passage",
    }
    monkeypatch.setattr(
        retriever,
        "retrieve_chroma_hits",
        lambda query, top_k=8, guideline_filter=None, use_cache=True: [hit],
    )
    monkeypatch.setattr(
        retriever,
        "fetch_neo4j_subgraph",
        lambda passage_ids: {"recommendations": [{"r": {"rec_id": "R1"}}], "conflicts": []},
    )
    linked_context = retriever.retrieve_hybrid_context("query", use_cache=False)
    assert linked_context["diagnostics"]["retrieval"]["hit_count"] == 1
    assert linked_context["diagnostics"]["graph"]["recommendation_rows"] == 1
    assert linked_context["diagnostics"]["graph"]["conflict_rows"] == 0


def test_subgraph_queries_return_linked_condition_passage_and_factor_name(monkeypatch):
    queries = []

    class FakeResult:
        def __init__(self, rows):
            self.rows = rows

        def data(self):
            return self.rows

    class FakeSession:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return None

        def run(self, query, **params):
            queries.append(query)
            if "MATCH (p:SourcePassage)" in query:
                return FakeResult([{"r": {"rec_id": "R1"}}])
            return FakeResult([])

    class FakeDriver:
        def session(self):
            return FakeSession()

        def close(self):
            return None

    monkeypatch.setattr(retriever, "_NEO4J_DRIVER", None)
    monkeypatch.setattr(retriever, "get_driver", lambda: FakeDriver())
    retriever.fetch_neo4j_subgraph(["p1"])

    assert "factor_name: f.canonical_name" in queries[0]
    assert "passage_id: coalesce(cp.passage_id, c.passage_id)" in queries[0]
    assert "factor_name: f2.canonical_name" in queries[1]
    assert "passage_id: coalesce(cp2.passage_id, c2.passage_id)" in queries[1]


def test_api_health_and_clarify():
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

    payload = {
        "session_state": {
            "query": "Should SGLT2i be started?",
            "profile": {"known": {}, "unknown": ["egfr"], "conflicting": {}},
            "competing_recs": [
                [{"rec_id": "R1", "action": "Start SGLT2i", "source_ref": "ADA p.2"}, [{"factor_id": "FACTOR_egfr", "operator": ">=", "normalized_value": "20", "role": "inclusion"}]],
                [{"rec_id": "R2", "action": "Stop SGLT2i", "source_ref": "NICE p.33"}, [{"factor_id": "FACTOR_egfr", "operator": "<", "normalized_value": "20", "role": "inclusion"}]],
            ],
            "disagreement_type": "Applicability difference",
            "current_factor": "egfr",
        },
        "user_answer": 28,
        "use_llm": False,
    }
    rc = client.post("/clarify", json=payload)
    assert rc.status_code == 200
    body = rc.json()
    assert body["resolved"] is True
    assert body["uncertainty_preserved"] is False
    assert len(body["applicable"]) == 1
    assert body["applicable"][0]["rec_id"] == "R1"


def test_single_recommendation_triggers_clarification(monkeypatch):
    monkeypatch.setattr(
        clarifier,
        "retrieve_hybrid_context",
        lambda q, top_k=8, use_cache=True: {
            "abstain": False,
            "best_similarity": 0.85,
            "target_guidelines": [],
            "hits": [{"guideline_id": "ADA_2025", "page_number": 2, "section": "11.5c", "passage_id": "p1", "source_ref": "ADA 2025, p.2", "text": "Finerenone if eGFR >=25."}],
            "subgraph": {
                "recommendations": [
                    {
                        "r": {"rec_id": "ADA_11.5c", "action": "Finerenone (ns-MRA)", "source_ref": "ADA 2025, p.2"},
                        "conditions": [{
                            "factor_id": "FACTOR_egfr",
                            "attribute": "eGFR",
                            "operator": ">=",
                            "value": "25",
                            "normalized_value": "25",
                            "role": "inclusion",
                            "normalized_unit": "mL/min/1.73m2",
                            "passage_id": "p1",
                            "source_ref": "ADA 2025, p.2",
                            "condition_source_text": "Finerenone if eGFR >=25.",
                        }],
                    }
                ],
                "conflicts": [],
            },
        },
    )
    out = clarifier.run_b5_live("Should a patient with CKD be started on finerenone?", use_llm=False)
    assert out["clarification_question"] is not None
    assert out["selected_factor"] == "egfr"
    assert out["decision_sensitivity_score"] > 0
    assert out["session_state"] is not None


def test_unresolved_kg_conflict_asks_and_preserves_uncertainty(monkeypatch):
    primary = {
        "r": {"rec_id": "R1", "action": "Start treatment", "direction": "recommend", "strength": "strong"},
        "g": {"guideline_id": "ADA_2025", "organization": "ADA", "version": "2025", "jurisdiction": "US", "care_setting": "General"},
        "p": {"passage_id": "p1", "page_number": 2, "section": "A", "source_ref": "ADA p.2", "verbatim_text": "Start treatment when eGFR is at least 20."},
        "conditions": [{
            "factor_id": "FACTOR_egfr", "attribute": "eGFR", "operator": ">=",
            "value": "20", "normalized_value": "20", "role": "inclusion",
            "passage_id": "p1", "source_ref": "ADA p.2",
            "condition_source_text": "Start treatment when eGFR is at least 20.",
        }],
    }
    competing = {
        "source_rec_id": "R1",
        "rel_type": "CONTRADICTS",
        "r2": {"rec_id": "R2", "action": "Avoid treatment", "direction": "against", "strength": "strong"},
        "g2": {"guideline_id": "NICE_NG203", "organization": "NICE", "version": "NG203", "jurisdiction": "UK", "care_setting": "General"},
        "p2": {"passage_id": "p2", "page_number": 3, "section": "B", "source_ref": "NICE p.3", "verbatim_text": "Avoid treatment when eGFR is below 20."},
        "conditions": [{
            "factor_id": "FACTOR_egfr", "attribute": "eGFR", "operator": "<",
            "value": "20", "normalized_value": "20", "role": "inclusion",
            "passage_id": "p2", "source_ref": "NICE p.3",
            "condition_source_text": "Avoid treatment when eGFR is below 20.",
        }],
    }
    monkeypatch.setattr(
        clarifier,
        "retrieve_hybrid_context",
        lambda query, top_k=8, use_cache=True: {
            "abstain": False,
            "best_similarity": 0.9,
            "target_guidelines": [],
            "hits": [{
                "guideline_id": "ADA_2025",
                "page_number": 2,
                "section": "A",
                "passage_id": "p1",
                "source_ref": "ADA p.2",
                "text": "Start treatment when eGFR is at least 20.",
                "similarity": 0.9,
            }],
            "subgraph": {"recommendations": [primary], "conflicts": [competing]},
        },
    )

    out = clarifier.run_b5_live("Should these recommendations apply?", use_llm=False)
    assert out["selected_factor"] == "egfr"
    assert out["missing_factors"] == ["egfr"]
    assert out["clarification_question"] is not None
    assert out["uncertainty_preserved"] is True
    assert out["pipeline_diagnostics"]["route"] == "conflict_pair"
    assert out["pipeline_diagnostics"]["conflict_selection"]["reason"] == "conflict_pair_selected"

    known_profile_out = clarifier.run_b5_live(
        "Should these recommendations apply to a patient with eGFR 40?",
        use_llm=False,
    )
    assert known_profile_out["clarification_question"] is None
    assert "Applicable recommendation:" in known_profile_out["answer"]
    assert known_profile_out["uncertainty_preserved"] is False

    primary["conditions"][0]["condition_source_text"] = "Treatment is recommended for selected patients."
    unsupported_out = clarifier.run_b5_live(
        "Should these recommendations apply to a patient with eGFR 40?",
        use_llm=False,
    )
    assert unsupported_out["abstained"] is True
    assert unsupported_out["disagreement_type"] == "ABSTAIN"
    assert "Applicable recommendation:" not in unsupported_out["answer"]
    assert unsupported_out["pipeline_diagnostics"]["classification"]["abstain_reason"] == (
        "condition_source_support_unverified"
    )

    primary["conditions"][0]["condition_source_text"] = "Start treatment when eGFR is at least 20."
    competing["conditions"][0].update(
        value="30",
        normalized_value="30",
        condition_source_text="Avoid treatment when eGFR is below 30.",
    )
    genuine_out = clarifier.run_b5_live("Should these recommendations apply?", use_llm=False)
    assert genuine_out["disagreement_type"] == "Genuine disagreement"
    assert genuine_out["clarification_question"] is None
    assert genuine_out["uncertainty_preserved"] is True


def test_conflict_pair_can_use_a_retrieved_non_top_passage(monkeypatch):
    top_recommendation = {
        "r": {"rec_id": "R0", "action": "Unrelated recommendation", "direction": "recommend"},
        "g": {"guideline_id": "KDIGO_2024"},
        "p": {"passage_id": "p0", "page_number": 1, "verbatim_text": "Unrelated recommendation."},
        "conditions": [],
    }
    relevant_recommendation = {
        "r": {"rec_id": "R1", "action": "Start SGLT2 inhibitor", "direction": "recommend"},
        "g": {"guideline_id": "ADA_2025"},
        "p": {"passage_id": "p1", "page_number": 2, "verbatim_text": "Start an SGLT2 inhibitor."},
        "conditions": [],
    }
    competing = {
        "source_rec_id": "R1",
        "rel_type": "CONTRADICTS",
        "r2": {"rec_id": "R2", "action": "Avoid SGLT2 inhibitor", "direction": "against"},
        "g2": {"guideline_id": "NICE_NG203"},
        "p2": {"passage_id": "p2", "page_number": 3, "verbatim_text": "Avoid an SGLT2 inhibitor."},
        "conditions": [],
    }
    monkeypatch.setattr(
        clarifier,
        "retrieve_hybrid_context",
        lambda query, top_k=8, use_cache=True: {
            "abstain": False,
            "best_similarity": 0.95,
            "target_guidelines": [],
            "hits": [
                {"guideline_id": "KDIGO_2024", "page_number": 1, "section": "", "passage_id": "p0",
                 "source_ref": "KDIGO p.1", "text": "Unrelated recommendation.", "similarity": 0.95},
                {"guideline_id": "ADA_2025", "page_number": 2, "section": "", "passage_id": "p1",
                 "source_ref": "ADA p.2", "text": "Start an SGLT2 inhibitor.", "similarity": 0.85},
            ],
            "subgraph": {
                "recommendations": [top_recommendation, relevant_recommendation],
                "conflicts": [competing],
            },
        },
    )

    out = clarifier.run_b5_live("Compare recommendations for SGLT2 inhibitors.", use_llm=False)

    assert out["pipeline_diagnostics"]["route"] == "conflict_pair"
    assert out["pipeline_diagnostics"]["conflict_selection"]["retrieved_supported_conflict_rows"] == 1
    assert out["pipeline_diagnostics"]["conflict_selection"]["selected_recommendation_ids"] == ["R1", "R2"]


def test_parse_patient_profile_from_query_only():
    prof = clarifier.parse_patient_profile_from_query(
        "A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) has serum potassium of 5.2 mmol/L."
    )
    assert prof.get_value("egfr") == 35.0
    assert prof.get_value("diabetes_type") == "T2D"
    assert prof.get_value("serum_potassium") == 5.2
    assert prof.state_of("pregnancy").value == "unknown"


def test_run_b5_live_abstains_on_low_similarity(monkeypatch):
    monkeypatch.setattr(
        clarifier,
        "retrieve_hybrid_context",
        lambda q, top_k=6, use_cache=True: {"abstain": True, "best_similarity": 0.21, "hits": [], "subgraph": {"recommendations": [], "conflicts": []}},
    )
    out = clarifier.run_b5_live("Herbal fibrosis dose?", clarifier.PatientProfile(), use_llm=False)
    assert out["abstained"] is True
    assert out["disagreement_type"] == "ABSTAIN"
    assert out["clarification_question"] is None


def test_baselines_b1_b2_and_comparison_table(monkeypatch):
    from src.baselines import b1_dense_rag, b2_prompted_rag
    from src.eval.compare_systems import _extract_row, format_comparison_table

    fake_hits = [
        {
            "passage_id": "p1",
            "guideline_id": "ADA_2025",
            "page_number": 2,
            "section": "11.5a",
            "source_ref": "ADA 2025, p.2",
            "text": "11.5a Recommend SGLT2i if eGFR >= 20.",
            "similarity": 0.9,
        }
    ]
    monkeypatch.setattr(b1_dense_rag, "retrieve_chroma_hits", lambda q, top_k=5, use_cache=True: fake_hits)
    monkeypatch.setattr(b1_dense_rag, "cached_llm_call", lambda prompt, **kw: "Recommend SGLT2i (ADA 2025, p.2).")
    pred1 = b1_dense_rag.run_b1_dense_rag("Start SGLT2i?")
    assert pred1.system_name == "B1_dense_rag"
    assert "ADA 2025" in pred1.predicted_answer
    assert len(pred1.citations) == 1

    monkeypatch.setattr(b2_prompted_rag, "retrieve_chroma_hits", lambda q, top_k=8, use_cache=True: fake_hits)
    monkeypatch.setattr(
        b2_prompted_rag,
        "cached_structured_llm_call",
        lambda prompt, response_model, **kw: response_model(
            answer="Depends on eGFR.",
            disagreement_type="Applicability difference",
            missing_factors=["eGFR"],
            clarification_question="What is eGFR?",
            abstained=False,
            uncertainty_preserved=True,
        ),
    )
    pred2 = b2_prompted_rag.run_b2_prompted_rag("Start SGLT2i?")
    assert pred2.system_name == "B2_prompted_rag"
    assert pred2.predicted_disagreement_type == "Applicability difference"
    assert pred2.clarification_questions == ["What is eGFR?"]

    row = _extract_row(
        "B5_live",
        {
            "conflict_classification": {"macro_f1": 0.7, "per_class_f1": {"Context difference": 0.5}},
            "missing_factors": {"f1": 0.6},
            "clarification": {"ask_precision": 1.0, "ask_recall": 0.8},
            "grounding_and_safety": {
                "citation_correctness": 0.85,
                "appropriate_abstention_rate": 1.0,
                "false_resolution_rate": 0.0,
            },
        },
    )
    md = format_comparison_table([row])
    assert "conflict_macro_f1" in md and "context_diff_f1" in md and "B5_live" in md
