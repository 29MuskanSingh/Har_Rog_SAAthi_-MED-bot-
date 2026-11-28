"""SQLite persistence layer for HAR-ROG SATHI sessions, dialogue state, and messages."""

from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "har_rog_sathi.db"


def get_db_path() -> Path:
    env_path = os.environ.get("HRS_DB_PATH")
    return Path(env_path) if env_path else DEFAULT_DB_PATH


def _connect() -> sqlite3.Connection:
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with _connect() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS sessions (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                language TEXT NOT NULL DEFAULT 'en',
                patient_context_json TEXT NOT NULL DEFAULT '{}',
                state_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                structured_json TEXT,
                created_at TEXT NOT NULL,
                FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_messages_session ON messages(session_id, id);
            """
        )


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def default_session_state() -> dict[str, Any]:
    return {
        "confirmed_symptoms": [],
        "negated_symptoms": [],
        "asked_symptoms": [],
        "duration_bucket": "2_3_days",
        "duration_explicit": False,
        "clarification_rounds": 0,
    }


def get_or_create_session(
    session_id: str,
    language: str = "en",
    patient_context: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    now = _now_iso()
    with _connect() as conn:
        row = conn.execute("SELECT * FROM sessions WHERE id = ?", (session_id,)).fetchone()
        if row:
            ctx = json.loads(row["patient_context_json"] or "{}")
            if patient_context:
                ctx = patient_context
                conn.execute(
                    "UPDATE sessions SET patient_context_json = ?, language = ?, updated_at = ? WHERE id = ?",
                    (json.dumps(ctx), language, now, session_id),
                )
            return {
                "id": row["id"],
                "title": row["title"],
                "language": language or row["language"],
                "patient_context": ctx,
                "state": {**default_session_state(), **json.loads(row["state_json"] or "{}")},
                "created_at": row["created_at"],
                "updated_at": row["updated_at"],
            }

        ctx = patient_context or {
            "age_group": "adult",
            "sex": "unspecified",
            "pregnant": False,
            "chronic_conditions": [],
        }
        state = default_session_state()
        title = "New Health Consultation" if language == "en" else "नया स्वास्थ्य परामर्श"
        conn.execute(
            """
            INSERT INTO sessions (id, title, language, patient_context_json, state_json, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (session_id, title, language, json.dumps(ctx), json.dumps(state), now, now),
        )
        return {
            "id": session_id,
            "title": title,
            "language": language,
            "patient_context": ctx,
            "state": state,
            "created_at": now,
            "updated_at": now,
        }


def update_session_state(
    session_id: str,
    state: dict[str, Any],
    title: Optional[str] = None,
    language: Optional[str] = None,
) -> None:
    now = _now_iso()
    with _connect() as conn:
        if title and language:
            conn.execute(
                "UPDATE sessions SET state_json = ?, title = ?, language = ?, updated_at = ? WHERE id = ?",
                (json.dumps(state), title, language, now, session_id),
            )
        elif title:
            conn.execute(
                "UPDATE sessions SET state_json = ?, title = ?, updated_at = ? WHERE id = ?",
                (json.dumps(state), title, now, session_id),
            )
        else:
            conn.execute(
                "UPDATE sessions SET state_json = ?, updated_at = ? WHERE id = ?",
                (json.dumps(state), now, session_id),
            )


def append_message(
    session_id: str,
    role: str,
    content: str,
    structured: Optional[dict[str, Any]] = None,
) -> int:
    now = _now_iso()
    with _connect() as conn:
        cur = conn.execute(
            """
            INSERT INTO messages (session_id, role, content, structured_json, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (session_id, role, content, json.dumps(structured) if structured else None, now),
        )
        conn.execute("UPDATE sessions SET updated_at = ? WHERE id = ?", (now, session_id))
        return int(cur.lastrowid)


def get_history(session_id: str) -> list[dict[str, Any]]:
    with _connect() as conn:
        rows = conn.execute(
            "SELECT id, role, content, structured_json, created_at FROM messages WHERE session_id = ? ORDER BY id ASC",
            (session_id,),
        ).fetchall()
    return [
        {
            "id": r["id"],
            "role": r["role"],
            "content": r["content"],
            "structured": json.loads(r["structured_json"]) if r["structured_json"] else None,
            "created_at": r["created_at"],
        }
        for r in rows
    ]


def list_sessions(limit: int = 30) -> list[dict[str, Any]]:
    with _connect() as conn:
        rows = conn.execute(
            """
            SELECT s.id, s.title, s.language, s.updated_at,
                   COUNT(m.id) AS message_count
            FROM sessions s
            LEFT JOIN messages m ON m.session_id = s.id
            GROUP BY s.id
            ORDER BY s.updated_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        out = []
        for r in rows:
            last_row = conn.execute(
                """
                SELECT structured_json FROM messages
                WHERE session_id = ? AND role = 'assistant' AND structured_json IS NOT NULL
                ORDER BY id DESC LIMIT 1
                """,
                (r["id"],),
            ).fetchone()
            last_triage = None
            if last_row and last_row["structured_json"]:
                last_triage = json.loads(last_row["structured_json"]).get("triage_level")
            out.append(
                {
                    "id": r["id"],
                    "title": r["title"],
                    "language": r["language"],
                    "updated_at": r["updated_at"],
                    "message_count": int(r["message_count"]),
                    "last_triage_level": last_triage,
                }
            )
    return out


def delete_session(session_id: str) -> bool:
    with _connect() as conn:
        conn.execute("DELETE FROM messages WHERE session_id = ?", (session_id,))
        cur = conn.execute("DELETE FROM sessions WHERE id = ?", (session_id,))
        return cur.rowcount > 0
