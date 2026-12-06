from __future__ import annotations

from fastapi.testclient import TestClient

from app.api import app
from src.engine import clarifier


def test_api_health_and_clarify():
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

    payload = {
        "competing_recs": [
            [{"rec_id": "R1", "action": "Start SGLT2i", "source_ref": "ADA p.2"}, [{"factor_id": "FACTOR_egfr", "operator": ">=", "normalized_value": "20", "role": "inclusion"}]],
            [{"rec_id": "R2", "action": "Stop SGLT2i", "source_ref": "NICE p.33"}, [{"factor_id": "FACTOR_egfr", "operator": "<", "normalized_value": "20", "role": "inclusion"}]],
        ],
        "known_factors": {},
        "unknown_factors": ["egfr"],
        "factor_key": "egfr",
        "user_answer": 28,
        "conflict_type": "Applicability difference",
    }
    rc = client.post("/clarify", json=payload)
    assert rc.status_code == 200
    body = rc.json()
    assert body["uncertainty_preserved"] is False
    assert len(body["applicable"]) == 1
    assert body["applicable"][0]["rec_id"] == "R1"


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
        lambda q, top_k=6: {"abstain": True, "best_similarity": 0.21, "hits": [], "subgraph": {"recommendations": [], "conflicts": []}},
    )
    out = clarifier.run_b5_live("Herbal fibrosis dose?", clarifier.PatientProfile(), use_llm=False)
    assert out["abstained"] is True
    assert out["disagreement_type"] == "ABSTAIN"
