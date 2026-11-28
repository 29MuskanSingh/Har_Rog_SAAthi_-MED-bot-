"""Pydantic v2 request and response schemas for HAR-ROG SATHI API."""

from __future__ import annotations

from typing import Any, Literal, Optional
from pydantic import BaseModel, Field


class PatientContext(BaseModel):
    age_group: Literal["child", "adult", "elderly"] = "adult"
    sex: Literal["unspecified", "female", "male", "other"] = "unspecified"
    pregnant: bool = False
    chronic_conditions: list[str] = Field(default_factory=list)


class ChatRequest(BaseModel):
    session_id: str = Field(..., min_length=1, max_length=100)
    message: str = Field(..., min_length=1, max_length=2000)
    language: Literal["en", "hi"] = "en"
    patient_context: Optional[PatientContext] = None
    confirm_symptom_id: Optional[str] = None
    negate_symptom_id: Optional[str] = None
    duration_override: Optional[Literal["1_day", "2_3_days", "4_7_days", "gt_7_days"]] = None


class PreviewRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    language: Literal["en", "hi"] = "en"
    patient_context: Optional[PatientContext] = None


class SymptomChip(BaseModel):
    id: str
    label: str
    is_red_flag: bool = False


class QuickReplyOption(BaseModel):
    label: str
    message: str
    confirm_symptom_id: Optional[str] = None
    negate_symptom_id: Optional[str] = None
    duration_override: Optional[Literal["1_day", "2_3_days", "4_7_days", "gt_7_days"]] = None


class FollowUpQuestion(BaseModel):
    symptom_id: Optional[str] = None
    question: str
    quick_replies: list[QuickReplyOption] = Field(default_factory=list)


class ConditionPrediction(BaseModel):
    id: str
    name: str
    confidence: float
    attribution: list[str] = Field(default_factory=list)
    summary: str
    hub_id: Optional[str] = None


class ChatResponse(BaseModel):
    session_id: str
    response_type: Literal["clarification", "triage", "emergency", "greeting"]
    reply: str
    extracted_symptoms: list[SymptomChip] = Field(default_factory=list)
    negated_symptoms: list[SymptomChip] = Field(default_factory=list)
    duration_bucket: str = "2_3_days"
    triage_level: Optional[Literal["low", "moderate", "high"]] = None
    red_flag: bool = False
    red_flag_reasons: list[str] = Field(default_factory=list)
    possible_conditions: list[ConditionPrediction] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    otc_safety_note: Optional[str] = None
    red_flag_watchouts: list[str] = Field(default_factory=list)
    follow_up_questions: list[FollowUpQuestion] = Field(default_factory=list)
    inference_ms: float = 0.0


class SessionSummary(BaseModel):
    id: str
    title: str
    language: str
    updated_at: str
    message_count: int
    last_triage_level: Optional[str] = None


class HistoryMessage(BaseModel):
    id: int
    role: Literal["user", "assistant"]
    content: str
    structured: Optional[dict[str, Any]] = None
    created_at: str
