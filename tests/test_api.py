"""FastAPI + SQLite end-to-end integration tests."""

from __future__ import annotations

import os
from pathlib import Path

from fastapi.testclient import TestClient


def test_full_api_lifecycle(tmp_path: Path):
    db_file = tmp_path / "test_hrs.db"
    os.environ["HRS_DB_PATH"] = str(db_file)

    from backend.main import app

    with TestClient(app) as client:
        # 1. Health check
        h = client.get("/api/health")
        assert h.status_code == 200
        assert h.json()["status"] == "ok"

        # 2. Diseases hub
        d = client.get("/api/diseases")
        assert d.status_code == 200
        assert len(d.json()) >= 6

        # 3. Model insights & stateless live preview
        m = client.get("/api/model-insights")
        assert m.status_code == 200
        assert "symptom_classifier" in m.json()

        prev = client.post(
            "/api/preview",
            json={"message": "I have high fever, pain behind eyes and severe joint pain for 3 days", "language": "en"},
        )
        assert prev.status_code == 200
        assert prev.json()["response_type"] == "triage"
        assert prev.json()["possible_conditions"][0]["id"] == "dengue"

        # 4. Multi-turn chat persistence & patient context update
        sid = "pytest-session-01"
        ctx_res = client.patch(
            f"/api/sessions/{sid}/context",
            json={"age_group": "elderly", "sex": "unspecified", "pregnant": False, "chronic_conditions": ["diabetes"]},
        )
        assert ctx_res.status_code == 200
        assert ctx_res.json()["patient_context"]["age_group"] == "elderly"
        r1 = client.post(
            "/api/chat",
            json={"session_id": sid, "message": "मुझे तेज बुखार और जोड़ों में दर्द है", "language": "hi"},
        )
        assert r1.status_code == 200
        assert r1.json()["red_flag"] is False

        r2 = client.post(
            "/api/chat",
            json={"session_id": sid, "message": "आंखों के पीछे दर्द भी है 3 दिन से", "language": "hi"},
        )
        assert r2.status_code == 200
        assert r2.json()["response_type"] == "triage"

        # 5. History & summary
        hist = client.get(f"/api/history/{sid}")
        assert hist.status_code == 200
        assert len(hist.json()["messages"]) == 4

        summ = client.get(f"/api/summary/{sid}")
        assert summ.status_code == 200
        assert len(summ.json()["confirmed_symptoms"]) >= 2

        # 6. Delete session
        dele = client.delete(f"/api/history/{sid}")
        assert dele.status_code == 200
        assert dele.json()["deleted"] is True
