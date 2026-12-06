from __future__ import annotations

from typing import Any, Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.engine.clarifier import re_evaluate_after_answer, run_b5_live
from src.engine.conflict import PatientProfile

app = FastAPI(
    title="ClarifyKG — Condition-Aware Clinical Guideline Clarification API",
    version="1.0.0",
)


class AskRequest(BaseModel):
    query: str
    known_factors: dict[str, Any] = Field(default_factory=dict)
    unknown_factors: list[str] = Field(default_factory=list)
    use_llm: bool = True


class ClarifyRequest(BaseModel):
    competing_recs: list[tuple[dict[str, Any], list[dict[str, Any]]]]
    known_factors: dict[str, Any] = Field(default_factory=dict)
    unknown_factors: list[str] = Field(default_factory=list)
    factor_key: str
    user_answer: Any
    conflict_type: str = "Applicability difference"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "system": "B5_ClarifyKG"}


@app.post("/ask")
def ask(req: AskRequest) -> dict[str, Any]:
    profile = PatientProfile(
        known={k.lower(): v for k, v in req.known_factors.items()},
        unknown={f.lower() for f in req.unknown_factors},
    )
    return run_b5_live(req.query, profile, use_llm=req.use_llm)


@app.post("/clarify")
def clarify(req: ClarifyRequest) -> dict[str, Any]:
    profile = PatientProfile(
        known={k.lower(): v for k, v in req.known_factors.items()},
        unknown={f.lower() for f in req.unknown_factors},
    )
    return re_evaluate_after_answer(
        req.competing_recs,
        profile,
        req.factor_key,
        req.user_answer,
        conflict_type=req.conflict_type,
    )
