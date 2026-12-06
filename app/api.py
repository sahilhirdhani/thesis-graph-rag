from __future__ import annotations

from typing import Any
from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.engine.clarifier import (
    ClarificationSessionState,
    continue_after_clarification,
    run_b5_live,
)
from src.engine.conflict import PatientProfile

app = FastAPI(
    title="ClarifyKG — Condition-Aware Clinical Guideline Clarification API",
    version="1.1.0",
)


class AskRequest(BaseModel):
    query: str
    known_factors: dict[str, Any] = Field(default_factory=dict)
    unknown_factors: list[str] = Field(default_factory=list)
    use_llm: bool = True


class ClarifyRequest(BaseModel):
    session_state: dict[str, Any]
    user_answer: Any
    use_llm: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "system": "B5_ClarifyKG"}


@app.post("/ask")
def ask(req: AskRequest) -> dict[str, Any]:
    profile = None
    if req.known_factors or req.unknown_factors:
        profile = PatientProfile(
            known={k.lower(): v for k, v in req.known_factors.items()},
            unknown={f.lower() for f in req.unknown_factors},
        )
    return run_b5_live(req.query, profile=profile, use_llm=req.use_llm)


@app.post("/clarify")
def clarify(req: ClarifyRequest) -> dict[str, Any]:
    sess = ClarificationSessionState(**req.session_state)
    return continue_after_clarification(sess, req.user_answer, use_llm=req.use_llm)
