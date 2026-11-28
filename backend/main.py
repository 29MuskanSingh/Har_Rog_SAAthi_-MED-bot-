"""FastAPI application for HAR-ROG SATHI (MedBot) AI Health Guidance System."""

from __future__ import annotations

import json
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend import database as db
from backend.schemas import (
    ChatRequest,
    ChatResponse,
    HistoryMessage,
    PatientContext,
    PreviewRequest,
    SessionSummary,
)
from backend.triage_engine import ClinicalTriageEngine

BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BACKEND_DIR.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
DISEASES_PATH = BACKEND_DIR / "data" / "diseases.json"

_engine: ClinicalTriageEngine | None = None


def get_engine() -> ClinicalTriageEngine:
    global _engine
    if _engine is None:
        _engine = ClinicalTriageEngine()
    return _engine


@asynccontextmanager
async def lifespan(_app: FastAPI):
    db.init_db()
    get_engine()
    yield


app = FastAPI(
    title="HAR-ROG SATHI (MedBot) API",
    description="Self-hosted Multilingual Clinical Triage & Disease Awareness Platform powered by custom-trained ML models.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health_check() -> dict[str, Any]:
    engine = get_engine()
    return {
        "status": "ok",
        "service": "HAR-ROG SATHI",
        "ai_engine": "custom-trained-ml",
        "num_diseases": engine.model_metrics["dataset"]["num_diseases"],
        "num_symptoms": engine.model_metrics["dataset"]["num_symptoms"],
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest) -> ChatResponse:
    engine = get_engine()
    ctx_dict = req.patient_context.model_dump() if req.patient_context else None
    session_record = db.get_or_create_session(
        session_id=req.session_id,
        language=req.language,
        patient_context=ctx_dict,
    )

    db.append_message(req.session_id, "user", req.message)
    response, new_state = engine.process_turn(req, session_record)

    # Auto-generate concise session title from first extracted symptoms or message snippet
    new_title = None
    default_titles = {"New Health Consultation", "नया स्वास्थ्य परामर्श"}
    if session_record["title"] in default_titles:
        if response.extracted_symptoms:
            labels = [s.label.split("(")[0].strip() for s in response.extracted_symptoms[:2]]
            new_title = " + ".join(labels)
        else:
            snippet = req.message.strip()[:34]
            new_title = snippet + ("..." if len(req.message.strip()) > 34 else "")

    db.update_session_state(
        req.session_id,
        state=new_state,
        title=new_title,
        language=req.language,
    )
    db.append_message(
        req.session_id,
        "assistant",
        response.reply,
        structured=response.model_dump(),
    )
    return response


@app.post("/api/preview", response_model=ChatResponse)
def preview_endpoint(req: PreviewRequest) -> ChatResponse:
    """Stateless live ML preview for the landing page without writing to SQLite history."""
    engine = get_engine()
    ctx_dict = (req.patient_context or PatientContext()).model_dump()
    ephemeral_session = {
        "id": "live-preview",
        "title": "Preview",
        "language": req.language,
        "patient_context": ctx_dict,
        "state": db.default_session_state(),
    }
    chat_req = ChatRequest(
        session_id="live-preview",
        message=req.message,
        language=req.language,
        patient_context=req.patient_context,
    )
    response, _ = engine.process_turn(chat_req, ephemeral_session)
    return response


@app.patch("/api/sessions/{session_id}/context")
def update_session_patient_context(session_id: str, ctx: PatientContext) -> dict[str, Any]:
    session = db.get_or_create_session(session_id, patient_context=ctx.model_dump())
    return {"session_id": session_id, "patient_context": session["patient_context"]}


@app.get("/api/diseases")
def get_diseases() -> list[dict[str, Any]]:
    with DISEASES_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


@app.get("/api/sessions", response_model=list[SessionSummary])
def list_chat_sessions() -> list[SessionSummary]:
    return [SessionSummary(**s) for s in db.list_sessions()]


@app.get("/api/history/{session_id}")
def get_chat_history(session_id: str) -> dict[str, Any]:
    session = db.get_or_create_session(session_id)
    messages = [HistoryMessage(**m).model_dump() for m in db.get_history(session_id)]
    return {
        "session_id": session_id,
        "title": session["title"],
        "language": session["language"],
        "patient_context": session["patient_context"],
        "state": session["state"],
        "messages": messages,
    }


@app.delete("/api/history/{session_id}")
def delete_chat_history(session_id: str) -> dict[str, Any]:
    deleted = db.delete_session(session_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"deleted": True, "session_id": session_id}


@app.get("/api/summary/{session_id}")
def get_doctor_visit_summary(
    session_id: str,
    language: str | None = Query(default=None, pattern="^(en|hi)$"),
) -> dict[str, Any]:
    engine = get_engine()
    history = db.get_history(session_id)
    if not history:
        raise HTTPException(status_code=404, detail="No consultation history found for this session")

    session = db.get_or_create_session(session_id)
    state = session["state"]
    lang = language or session["language"]

    last_structured = None
    for msg in reversed(history):
        if msg["role"] == "assistant" and msg["structured"]:
            last_structured = msg["structured"]
            break

    confirmed = [engine._symptom_label(s, lang) for s in state.get("confirmed_symptoms", [])]
    negated = [engine._symptom_label(s, lang) for s in state.get("negated_symptoms", [])]

    return {
        "session_id": session_id,
        "title": session["title"],
        "language": lang,
        "patient_context": session["patient_context"],
        "duration_bucket": state.get("duration_bucket", "2_3_days"),
        "confirmed_symptoms": confirmed,
        "negated_symptoms": negated,
        "triage_level": last_structured.get("triage_level") if last_structured else None,
        "red_flag": last_structured.get("red_flag", False) if last_structured else False,
        "possible_conditions": last_structured.get("possible_conditions", []) if last_structured else [],
        "recommendations": last_structured.get("recommendations", []) if last_structured else [],
        "otc_safety_note": last_structured.get("otc_safety_note") if last_structured else None,
    }


@app.get("/api/model-insights")
def get_model_insights() -> dict[str, Any]:
    engine = get_engine()
    return engine.model_metrics


if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

    @app.get("/")
    def serve_index() -> FileResponse:
        return FileResponse(FRONTEND_DIR / "index.html")
