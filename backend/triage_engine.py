"""
Hybrid Clinical Triage Engine for HAR-ROG SATHI.

Loads our locally trained ML artifacts (zero external LLM API calls):
1. Structured Symptom-Vector Disease Classifier
2. Multilingual Free-Text Disease Classifier (auxiliary semantic signal)
3. Trained Clinical Triage Urgency Classifier
4. Bayesian / Shannon-Entropy Follow-Up Question Selector
5. Deterministic Negation-Aware Emergency Red-Flag Safety Layer
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd

from backend.nlp_extractor import MultilingualSymptomExtractor
from backend.schemas import (
    ChatRequest,
    ChatResponse,
    ConditionPrediction,
    FollowUpQuestion,
    QuickReplyOption,
    SymptomChip,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
KB_PATH = PROJECT_ROOT / "ml" / "data" / "clinical_kb.json"
ARTIFACTS_DIR = PROJECT_ROOT / "ml" / "artifacts"
METRICS_PATH = ARTIFACTS_DIR / "model_metrics.json"


class ClinicalTriageEngine:
    def __init__(self) -> None:
        with KB_PATH.open("r", encoding="utf-8") as f:
            self.kb: dict[str, Any] = json.load(f)

        self.symptoms_by_id = {s["id"]: s for s in self.kb["symptoms"]}
        self.diseases_by_id = {d["id"]: d for d in self.kb["diseases"]}
        self.extractor = MultilingualSymptomExtractor(self.kb)

        sym_bundle = joblib.load(ARTIFACTS_DIR / "symptom_disease_model.joblib")
        self.sym_model = sym_bundle["model"]
        self.symptom_cols: list[str] = sym_bundle["symptom_cols"]
        self.symptom_col_ids: list[str] = [c.replace("sym_", "") for c in self.symptom_cols]

        self.text_model = joblib.load(ARTIFACTS_DIR / "text_disease_model.joblib")
        self.triage_model = joblib.load(ARTIFACTS_DIR / "triage_model.joblib")
        self.entropy_priors = joblib.load(ARTIFACTS_DIR / "entropy_priors.joblib")

        with METRICS_PATH.open("r", encoding="utf-8") as f:
            self.model_metrics: dict[str, Any] = json.load(f)

    def _symptom_label(self, sym_id: str, lang: str) -> str:
        s = self.symptoms_by_id.get(sym_id)
        if not s:
            return sym_id
        return s["label_hi"] if lang == "hi" else s["label_en"]

    def _to_chips(self, sym_ids: list[str], lang: str) -> list[SymptomChip]:
        chips = []
        for sid in sym_ids:
            s = self.symptoms_by_id.get(sid)
            if s:
                chips.append(
                    SymptomChip(
                        id=sid,
                        label=self._symptom_label(sid, lang),
                        is_red_flag=bool(s["is_red_flag"]),
                    )
                )
        return chips

    def _predict_disease_probs(
        self,
        confirmed: list[str],
        negated: list[str],
        raw_text: str,
    ) -> dict[str, float]:
        vec = np.zeros((1, len(self.symptom_col_ids)), dtype=np.float32)
        for idx, sid in enumerate(self.symptom_col_ids):
            if sid in confirmed:
                vec[0, idx] = 1.0

        sym_probs = self.sym_model.predict_proba(vec)[0]
        classes = list(self.sym_model.classes_)
        prob_map = {cls: float(p) for cls, p in zip(classes, sym_probs)}

        # Blend auxiliary free-text probabilities for nuanced phrasing
        text_probs = self.text_model.predict_proba([raw_text])[0]
        text_classes = list(self.text_model.classes_)
        text_weight = 0.22 if len(confirmed) <= 2 else 0.10
        for cls, p in zip(text_classes, text_probs):
            prob_map[cls] = (1.0 - text_weight) * prob_map.get(cls, 0.0) + text_weight * float(p)

        # Penalize diseases whose core symptoms were explicitly negated
        for cls in list(prob_map.keys()):
            d = self.diseases_by_id[cls]
            neg_core = sum(1 for c in d["core_symptoms"] if c in negated)
            if neg_core > 0:
                prob_map[cls] *= max(0.25, 1.0 - 0.35 * neg_core)

        total = sum(prob_map.values()) or 1.0
        return {k: v / total for k, v in prob_map.items()}

    def _select_information_gain_questions(
        self,
        confirmed: list[str],
        negated: list[str],
        asked: list[str],
        prob_map: dict[str, float],
        lang: str,
        ask_duration: bool,
    ) -> list[FollowUpQuestion]:
        """
        Compute expected Shannon entropy reduction across the top-4 candidate diseases
        for every candidate unasked non-red-flag symptom, picking the top 2 questions.
        """
        classes: list[str] = self.entropy_priors["classes"]
        sym_ids: list[str] = self.entropy_priors["symptom_ids"]
        cond_probs = np.array(self.entropy_priors["cond_probs"], dtype=np.float64)

        post = np.array([prob_map.get(c, 0.0) for c in classes], dtype=np.float64)
        post /= post.sum() or 1.0

        def entropy(p: np.ndarray) -> float:
            p = p[p > 1e-12]
            return float(-np.sum(p * np.log2(p)))

        base_h = entropy(post)
        excluded = set(confirmed) | set(negated) | set(asked)
        # Prioritize distinguishing symptoms among top 4 diseases
        top_cls_idx = set(np.argsort(post)[-4:].tolist())

        scored: list[tuple[float, str]] = []
        for s_idx, sid in enumerate(sym_ids):
            if sid in excluded:
                continue
            sym_meta = self.symptoms_by_id.get(sid)
            if not sym_meta or sym_meta["is_red_flag"]:
                continue

            # Only consider symptoms relevant to top candidate diseases
            p_s_given_d = cond_probs[:, s_idx]
            if max(p_s_given_d[i] for i in top_cls_idx) < 0.25:
                continue

            p_yes = float(np.sum(post * p_s_given_d))
            p_no = 1.0 - p_yes
            if p_yes < 0.05 or p_no < 0.05:
                continue

            post_yes = (post * p_s_given_d) / p_yes
            post_no = (post * (1.0 - p_s_given_d)) / p_no
            ig = base_h - (p_yes * entropy(post_yes) + p_no * entropy(post_no))
            scored.append((ig, sid))

        scored.sort(reverse=True, key=lambda x: x[0])
        questions: list[FollowUpQuestion] = []

        for _, sid in scored[:2]:
            label = self._symptom_label(sid, lang)
            if lang == "hi":
                q_text = f"क्या आपको '{label}' भी महसूस हो रहा है?"
                yes_lbl, no_lbl = f"हाँ, {label}", f"नहीं, {label} नहीं"
            else:
                q_text = f"Are you also experiencing {label}?"
                yes_lbl, no_lbl = f"Yes, {label}", f"No {label}"

            questions.append(
                FollowUpQuestion(
                    symptom_id=sid,
                    question=q_text,
                    quick_replies=[
                        QuickReplyOption(label=yes_lbl, message=yes_lbl, confirm_symptom_id=sid),
                        QuickReplyOption(label=no_lbl, message=no_lbl, negate_symptom_id=sid),
                    ],
                )
            )

        if ask_duration:
            if lang == "hi":
                questions.append(
                    FollowUpQuestion(
                        symptom_id=None,
                        question="ये लक्षण कितने समय से हैं?",
                        quick_replies=[
                            QuickReplyOption(label="आज / 1 दिन से", message="1 दिन से", duration_override="1_day"),
                            QuickReplyOption(label="2–3 दिन से", message="2-3 दिन से", duration_override="2_3_days"),
                            QuickReplyOption(label="4–7 दिन से", message="4-7 दिन से", duration_override="4_7_days"),
                            QuickReplyOption(label="1 हफ्ते से अधिक", message="1 हफ्ते से अधिक", duration_override="gt_7_days"),
                        ],
                    )
                )
            else:
                questions.append(
                    FollowUpQuestion(
                        symptom_id=None,
                        question="How long have you had these symptoms?",
                        quick_replies=[
                            QuickReplyOption(label="Today (1 day)", message="Since 1 day", duration_override="1_day"),
                            QuickReplyOption(label="2–3 days", message="For 2-3 days", duration_override="2_3_days"),
                            QuickReplyOption(label="4–7 days", message="For 4-7 days", duration_override="4_7_days"),
                            QuickReplyOption(label="> 1 week", message="More than 1 week", duration_override="gt_7_days"),
                        ],
                    )
                )

        return questions

    def _predict_triage(
        self,
        confirmed: list[str],
        top_disease_id: str,
        duration_bucket: str,
        patient_ctx: dict[str, Any],
        has_red_flag: bool,
    ) -> str:
        if has_red_flag:
            return "high"

        base_triage = self.diseases_by_id[top_disease_id]["base_triage"]
        weights = [self.symptoms_by_id[s]["severity_weight"] for s in confirmed if s in self.symptoms_by_id]
        sev_sum = float(sum(weights))
        sev_max = float(max(weights)) if weights else 1.0
        has_chronic = 1 if patient_ctx.get("chronic_conditions") else 0

        feat_df = pd.DataFrame(
            [
                {
                    "age_group": patient_ctx.get("age_group", "adult"),
                    "duration_bucket": duration_bucket,
                    "disease_base_triage": base_triage,
                    "has_chronic": has_chronic,
                    "symptom_count": len(confirmed),
                    "severity_sum": sev_sum,
                    "severity_max": sev_max,
                }
            ]
        )
        pred_triage = str(self.triage_model.predict(feat_df)[0])

        # Clinical safety escalation guardrails
        is_vulnerable = (
            patient_ctx.get("age_group") in ("child", "elderly")
            or bool(patient_ctx.get("pregnant"))
            or has_chronic == 1
        )
        if base_triage == "high":
            return "high"
        if is_vulnerable and "high_fever" in confirmed and pred_triage == "low":
            return "moderate"
        if is_vulnerable and duration_bucket in ("4_7_days", "gt_7_days") and pred_triage == "moderate":
            return "high"
        return pred_triage

    def process_turn(
        self,
        req: ChatRequest,
        session_record: dict[str, Any],
    ) -> tuple[ChatResponse, dict[str, Any]]:
        t0 = time.perf_counter()
        lang = req.language
        state = dict(session_record["state"])
        patient_ctx = session_record["patient_context"]

        confirmed: list[str] = list(state.get("confirmed_symptoms", []))
        negated: list[str] = list(state.get("negated_symptoms", []))
        asked: list[str] = list(state.get("asked_symptoms", []))
        duration_bucket: str = state.get("duration_bucket", "2_3_days")
        duration_explicit: bool = bool(state.get("duration_explicit", False))
        clarification_rounds: int = int(state.get("clarification_rounds", 0))

        # 1. Extract from free text + explicit quick-reply overrides
        extracted = self.extractor.extract(req.message)
        if extracted.duration_explicit:
            duration_bucket = extracted.duration_bucket
            duration_explicit = True
        if req.duration_override:
            duration_bucket = req.duration_override
            duration_explicit = True

        for sid in extracted.confirmed_symptoms:
            if sid in negated:
                negated.remove(sid)
            if sid not in confirmed:
                confirmed.append(sid)

        for sid in extracted.negated_symptoms:
            if sid in confirmed:
                confirmed.remove(sid)
            if sid not in negated:
                negated.append(sid)

        if req.confirm_symptom_id and req.confirm_symptom_id in self.symptoms_by_id:
            sid = req.confirm_symptom_id
            if sid in negated:
                negated.remove(sid)
            if sid not in confirmed:
                confirmed.append(sid)

        if req.negate_symptom_id and req.negate_symptom_id in self.symptoms_by_id:
            sid = req.negate_symptom_id
            if sid in confirmed:
                confirmed.remove(sid)
            if sid not in negated:
                negated.append(sid)

        # 2. Check Emergency Red Flags immediately (never delay for clarification)
        red_flag_ids = [s for s in confirmed if self.symptoms_by_id.get(s, {}).get("is_red_flag")]
        has_red_flag = len(red_flag_ids) > 0
        red_flag_reasons = [self._symptom_label(s, lang) for s in red_flag_ids]

        if has_red_flag:
            state.update(
                {
                    "confirmed_symptoms": confirmed,
                    "negated_symptoms": negated,
                    "asked_symptoms": asked,
                    "duration_bucket": duration_bucket,
                    "duration_explicit": duration_explicit,
                    "clarification_rounds": clarification_rounds,
                }
            )
            if lang == "hi":
                reply = (
                    "आपातकालीन चेतावनी: आपके द्वारा बताए गए लक्षण ("
                    + ", ".join(red_flag_reasons)
                    + ") गंभीर हो सकते हैं। कृपया तुरंत नजदीकी अस्पताल के इमरजेंसी विभाग में जाएं या 112 / 108 पर कॉल करें।"
                )
                recs = [
                    "तुरंत 112 (राष्ट्रीय आपातकालीन) या 108 (एम्बुलेंस) पर कॉल करें।",
                    "मानसिक संकट के लिए 14416 (Tele-MANAS) पर संपर्क करें।",
                    "खुद वाहन चलाकर अस्पताल न जाएं—परिवार या पड़ोसी की मदद लें।",
                ]
            else:
                reply = (
                    "EMERGENCY ALERT: Your reported symptom(s) ("
                    + ", ".join(red_flag_reasons)
                    + ") require immediate medical evaluation. Please go to the nearest emergency room or call 112 / 108 right away."
                )
                recs = [
                    "Call 112 (National Emergency) or 108 (Ambulance) immediately.",
                    "For acute emotional/mental distress, call 14416 (Tele-MANAS 24x7).",
                    "Do not drive yourself to the hospital—ask someone nearby to assist.",
                ]

            inf_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            resp = ChatResponse(
                session_id=req.session_id,
                response_type="emergency",
                reply=reply,
                extracted_symptoms=self._to_chips(confirmed, lang),
                negated_symptoms=self._to_chips(negated, lang),
                duration_bucket=duration_bucket,
                triage_level="high",
                red_flag=True,
                red_flag_reasons=red_flag_reasons,
                possible_conditions=[],
                recommendations=recs,
                otc_safety_note=(
                    "आपातकालीन स्थिति में बिना डॉक्टर की जांच के कोई गोली या घरेलू नुस्खा न लें।"
                    if lang == "hi"
                    else "Do not take unprescribed medication or wait to see if emergency symptoms settle."
                ),
                red_flag_watchouts=red_flag_reasons,
                follow_up_questions=[],
                inference_ms=inf_ms,
            )
            return resp, state

        # 3. Handle empty / vague non-symptom greeting
        if not confirmed:
            if lang == "hi":
                reply = (
                    "मैं आपके लक्षणों को समझने के लिए तैयार हूँ। कृपया बताएं कि आपको क्या तकलीफ हो रही है "
                    "(जैसे: तेज बुखार, सिरदर्द, खांसी, पेट दर्द, या त्वचा पर दाने) और कितने दिनों से है?"
                )
                starter_q = FollowUpQuestion(
                    question="सामान्य लक्षण चुनें या नीचे टाइप करें:",
                    quick_replies=[
                        QuickReplyOption(label="तेज बुखार व सिरदर्द", message="मुझे 2 दिन से तेज बुखार और सिरदर्द है"),
                        QuickReplyOption(label="खांसी व गले में खराश", message="मुझे सूखी खांसी और गले में खराश है"),
                        QuickReplyOption(label="पेट दर्द व उल्टी", message="मुझे पेट में दर्द और उल्टी हो रही है"),
                        QuickReplyOption(label="त्वचा पर दाने व खुजली", message="मेरी त्वचा पर गोल दाने और तेज खुजली है"),
                    ],
                )
            else:
                reply = (
                    "I'm ready to help assess your symptoms. Please describe what you're feeling "
                    "(for example: fever, cough, stomach pain, burning urination, or skin rash) and for how many days."
                )
                starter_q = FollowUpQuestion(
                    question="Pick a common symptom group or describe yours below:",
                    quick_replies=[
                        QuickReplyOption(label="Fever & Headache", message="I have had high fever and headache for 2 days"),
                        QuickReplyOption(label="Cough & Sore Throat", message="I have dry cough, sore throat and runny nose"),
                        QuickReplyOption(label="Stomach Pain & Nausea", message="I have stomach pain, nausea and loose motions"),
                        QuickReplyOption(label="Skin Rash & Itching", message="I have a ring shaped itchy skin rash"),
                    ],
                )
            inf_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            resp = ChatResponse(
                session_id=req.session_id,
                response_type="clarification",
                reply=reply,
                extracted_symptoms=[],
                negated_symptoms=self._to_chips(negated, lang),
                duration_bucket=duration_bucket,
                triage_level=None,
                red_flag=False,
                follow_up_questions=[starter_q],
                inference_ms=inf_ms,
            )
            return resp, state

        # 4. Run Hybrid ML Disease Classification
        prob_map = self._predict_disease_probs(confirmed, negated, req.message)
        ranked = sorted(prob_map.items(), key=lambda x: x[1], reverse=True)
        top_id, top_prob = ranked[0]

        # 5. Information-Gain Clarification Check (when symptoms are few & ambiguity is high)
        needs_clarification = (
            clarification_rounds < 2
            and len(confirmed) <= 2
            and top_prob < 0.58
        )
        if needs_clarification:
            questions = self._select_information_gain_questions(
                confirmed=confirmed,
                negated=negated,
                asked=asked,
                prob_map=prob_map,
                lang=lang,
                ask_duration=not duration_explicit,
            )
            if questions:
                for q in questions:
                    if q.symptom_id and q.symptom_id not in asked:
                        asked.append(q.symptom_id)
                clarification_rounds += 1
                state.update(
                    {
                        "confirmed_symptoms": confirmed,
                        "negated_symptoms": negated,
                        "asked_symptoms": asked,
                        "duration_bucket": duration_bucket,
                        "duration_explicit": duration_explicit,
                        "clarification_rounds": clarification_rounds,
                    }
                )
                sym_names = ", ".join(self._symptom_label(s, lang) for s in confirmed)
                if lang == "hi":
                    reply = (
                        f"मैंने आपके मुख्य लक्षण दर्ज कर लिए हैं ({sym_names})। "
                        "सही मार्गदर्शन के लिए नीचे दिए गए 2–3 छोटे सवालों के जवाब दें:"
                    )
                else:
                    reply = (
                        f"I've noted your symptom(s): {sym_names}. "
                        "To narrow down possible causes accurately, please tap or answer these quick questions:"
                    )
                inf_ms = round((time.perf_counter() - t0) * 1000.0, 2)
                resp = ChatResponse(
                    session_id=req.session_id,
                    response_type="clarification",
                    reply=reply,
                    extracted_symptoms=self._to_chips(confirmed, lang),
                    negated_symptoms=self._to_chips(negated, lang),
                    duration_bucket=duration_bucket,
                    triage_level=None,
                    red_flag=False,
                    follow_up_questions=questions,
                    inference_ms=inf_ms,
                )
                return resp, state

        # 6. Full Structured Triage Response
        top_conditions: list[ConditionPrediction] = []
        for did, prob in ranked[:3]:
            d = self.diseases_by_id[did]
            matched_core = [self._symptom_label(s, lang) for s in confirmed if s in d["core_symptoms"]]
            matched_sec = [self._symptom_label(s, lang) for s in confirmed if s in d["secondary_symptoms"]]
            attribution = matched_core + matched_sec
            top_conditions.append(
                ConditionPrediction(
                    id=did,
                    name=d["name_hi"] if lang == "hi" else d["name_en"],
                    confidence=round(prob * 100.0, 1),
                    attribution=attribution,
                    summary=d["summary_hi"] if lang == "hi" else d["summary_en"],
                    hub_id=d.get("hub_id"),
                )
            )

        primary = self.diseases_by_id[top_id]
        triage_level = self._predict_triage(
            confirmed=confirmed,
            top_disease_id=top_id,
            duration_bucket=duration_bucket,
            patient_ctx=patient_ctx,
            has_red_flag=False,
        )

        recs = primary["home_care_hi"] if lang == "hi" else primary["home_care_en"]
        otc_note = primary["otc_safety_hi"] if lang == "hi" else primary["otc_safety_en"]
        watchouts = primary["red_flag_watchouts_hi"] if lang == "hi" else primary["red_flag_watchouts_en"]

        top_name = top_conditions[0].name
        if lang == "hi":
            triage_txt = {"low": "कम (घरेलू देखभाल)", "moderate": "मध्यम (जल्द डॉक्टर से मिलें)", "high": "उच्च (तुरंत चिकित्सा जांच)"}[triage_level]
            reply = (
                f"आपके लक्षणों के आधार पर प्रारंभिक आकलन तैयार है। संभावित प्रमुख स्थिति: **{top_name}** "
                f"(प्राथमिकता स्तर: **{triage_txt}**)। यह केवल शैक्षिक मार्गदर्शन है, अंतिम निदान नहीं।"
            )
        else:
            triage_txt = {"low": "Low - Self-Care", "moderate": "Moderate - Consult a Doctor Soon", "high": "High - Seek Prompt Medical Attention"}[triage_level]
            reply = (
                f"Based on your reported symptoms, here is your structured assessment. Most aligned pattern: **{top_name}** "
                f"(Triage Level: **{triage_txt}**). Remember, this is educational guidance—not a medical diagnosis."
            )

        state.update(
            {
                "confirmed_symptoms": confirmed,
                "negated_symptoms": negated,
                "asked_symptoms": asked,
                "duration_bucket": duration_bucket,
                "duration_explicit": duration_explicit,
                "clarification_rounds": clarification_rounds,
            }
        )
        inf_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        resp = ChatResponse(
            session_id=req.session_id,
            response_type="triage",
            reply=reply,
            extracted_symptoms=self._to_chips(confirmed, lang),
            negated_symptoms=self._to_chips(negated, lang),
            duration_bucket=duration_bucket,
            triage_level=triage_level,
            red_flag=False,
            red_flag_reasons=[],
            possible_conditions=top_conditions,
            recommendations=recs,
            otc_safety_note=otc_note,
            red_flag_watchouts=watchouts,
            follow_up_questions=[],
            inference_ms=inf_ms,
        )
        return resp, state
