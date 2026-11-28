"""Tests for multilingual symptom, negation, typo, and duration extraction."""

from __future__ import annotations

import json
from pathlib import Path

from backend.nlp_extractor import MultilingualSymptomExtractor

KB_PATH = Path(__file__).resolve().parent.parent / "ml" / "data" / "clinical_kb.json"
with KB_PATH.open("r", encoding="utf-8") as f:
    KB = json.load(f)

extractor = MultilingualSymptomExtractor(KB)


def test_english_symptoms_and_duration():
    res = extractor.extract("I have had high fever, body ache and dry cough for 3 days")
    assert "high_fever" in res.confirmed_symptoms
    assert "mild_fever" not in res.confirmed_symptoms
    assert "body_ache" in res.confirmed_symptoms
    assert "dry_cough" in res.confirmed_symptoms
    assert res.duration_bucket == "2_3_days"
    assert res.duration_explicit is True


def test_negation_prevents_false_emergency():
    res = extractor.extract("I have mild fever and cough, but no chest pain and no shortness of breath.")
    assert "mild_fever" in res.confirmed_symptoms
    assert "dry_cough" in res.confirmed_symptoms
    assert "chest_pain" not in res.confirmed_symptoms
    assert "shortness_of_breath" not in res.confirmed_symptoms
    assert "chest_pain" in res.negated_symptoms
    assert "shortness_of_breath" in res.negated_symptoms


def test_hinglish_and_hindi_extraction():
    hing = extractor.extract("mujhe 4 din se tez bukhar aur aankhon ke peeche dard hai, seene mein dard nahi hai")
    assert "high_fever" in hing.confirmed_symptoms
    assert "retro_orbital_pain" in hing.confirmed_symptoms
    assert "chest_pain" in hing.negated_symptoms
    assert hing.duration_bucket == "4_7_days"

    hindi = extractor.extract("मुझे तेज बुखार और जोड़ों में दर्द है।")
    assert "high_fever" in hindi.confirmed_symptoms
    assert "severe_joint_pain" in hindi.confirmed_symptoms


def test_fuzzy_typo_recovery():
    res = extractor.extract("I have severe headach and vomting since morning")
    assert "headache" in res.confirmed_symptoms
    assert "vomiting" in res.confirmed_symptoms
    assert res.duration_bucket == "1_day"
