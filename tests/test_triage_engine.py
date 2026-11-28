"""Clinical safety & triage engine unit tests."""

from __future__ import annotations

from backend.database import default_session_state
from backend.schemas import ChatRequest
from backend.triage_engine import ClinicalTriageEngine


def _mock_session(age_group="adult", pregnant=False, chronic=None):
    return {
        "id": "unit-test",
        "title": "Test",
        "language": "en",
        "patient_context": {
            "age_group": age_group,
            "sex": "unspecified",
            "pregnant": pregnant,
            "chronic_conditions": chronic or [],
        },
        "state": default_session_state(),
    }


def test_emergency_red_flag_triggers_immediately():
    engine = ClinicalTriageEngine()
    req = ChatRequest(
        session_id="unit-test",
        message="I suddenly have severe chest pain and difficulty breathing",
        language="en",
    )
    resp, _ = engine.process_turn(req, _mock_session())
    assert resp.response_type == "emergency"
    assert resp.red_flag is True
    assert resp.triage_level == "high"
    assert len(resp.red_flag_reasons) >= 1


def test_negated_red_flag_does_not_trigger_emergency():
    engine = ClinicalTriageEngine()
    req = ChatRequest(
        session_id="unit-test",
        message="I have runny nose, sneezing and sore throat for 2 days. No chest pain or difficulty breathing.",
        language="en",
    )
    resp, _ = engine.process_turn(req, _mock_session())
    assert resp.red_flag is False
    assert resp.response_type != "emergency"


def test_dengue_nsaid_safety_guardrail():
    engine = ClinicalTriageEngine()
    req = ChatRequest(
        session_id="unit-test",
        message="I have high fever, pain behind eyes, severe joint pain and body ache for 3 days",
        language="en",
    )
    resp, _ = engine.process_turn(req, _mock_session())
    assert resp.response_type == "triage"
    assert any(c.id == "dengue" for c in resp.possible_conditions)
    assert resp.otc_safety_note is not None
    assert "nsaid" in resp.otc_safety_note.lower() or "ibuprofen" in resp.otc_safety_note.lower()


def test_clarification_flow_on_ambiguous_input():
    engine = ClinicalTriageEngine()
    req = ChatRequest(
        session_id="unit-test",
        message="I have fever",
        language="en",
    )
    resp, state = engine.process_turn(req, _mock_session())
    assert resp.response_type == "clarification"
    assert resp.triage_level is None
    assert len(resp.follow_up_questions) >= 1
    assert state["clarification_rounds"] == 1
