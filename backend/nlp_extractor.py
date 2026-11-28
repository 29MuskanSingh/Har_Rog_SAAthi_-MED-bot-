"""
Multilingual (English, Hindi, Hinglish) Symptom, Negation & Duration Extractor.

Uses clause-level negation detection + exact phrase matching + bounded fuzzy matching
so typos ("headach", "bukhaar") map cleanly while negated symptoms ("no chest pain",
"seene mein dard nahi hai") are excluded from active symptoms and tracked separately.
"""

from __future__ import annotations

import difflib
import re
from dataclasses import dataclass
from typing import Any

CLAUSE_SPLIT_RE = re.compile(r"[.;,\n]+|\b(?:but|except|however|par|lekin|magar|और|लेकिन|मगर|पर)\b", re.IGNORECASE)

NEGATION_CUES = (
    "no ",
    "not ",
    "without ",
    "neither ",
    "never ",
    "don't have",
    "do not have",
    "dont have",
    "haven't",
    "havent",
    "denied ",
    "absent",
    "nahi",
    "nahin",
    "na ",
    "mat ",
    "नहीं",
    "नही",
    "ना ",
    "बिना ",
)

POST_NEGATION_CUES = (
    "nahi hai",
    "nahi ho raha",
    "nahin hai",
    "नहीं है",
    "नहीं हो रहा",
    "नहीं आ रहा",
)


@dataclass
class ExtractionResult:
    confirmed_symptoms: list[str]
    negated_symptoms: list[str]
    duration_bucket: str
    duration_explicit: bool


class MultilingualSymptomExtractor:
    def __init__(self, kb: dict[str, Any]) -> None:
        self.symptoms = kb["symptoms"]
        self.symptoms_by_id = {s["id"]: s for s in self.symptoms}
        # Precompute synonym tuples sorted longest-first for greedy phrase matching
        self.phrase_index: list[tuple[str, str, bool]] = []
        for sym in self.symptoms:
            for syn in sym["synonyms"]:
                norm = self._normalize(syn)
                if norm:
                    self.phrase_index.append((norm, sym["id"], bool(sym["is_red_flag"])))
        self.phrase_index.sort(key=lambda item: len(item[0]), reverse=True)

    @staticmethod
    def _normalize(text: str) -> str:
        text = text.lower().strip()
        # Keep Devanagari (\u0900-\u097F), alphanumeric, spaces
        text = re.sub(r"[^\w\s\u0900-\u097f]", " ", text)
        return re.sub(r"\s+", " ", text).strip()

    @staticmethod
    def extract_duration(text: str) -> tuple[str, bool]:
        lower = text.lower()
        # Check explicit week/month mentions
        if re.search(r"\b(\d+)\s*(week|weeks|wk|wks|hafta|hafte|सप्ताह|हफ्ते)\b", lower):
            m = re.search(r"\b(\d+)\s*(week|weeks|wk|wks|hafta|hafte|सप्ताह|हफ्ते)\b", lower)
            weeks = int(m.group(1)) if m else 1
            return ("gt_7_days" if weeks >= 1 else "4_7_days"), True
        if any(p in lower for p in ("month", "mahine", "महीने", "more than a week", "over a week", "10 days", "14 days", "2 weeks")):
            return "gt_7_days", True

        # Check explicit N days / din
        m_days = re.search(r"\b(\d+)\s*(day|days|din|दिन)\b", lower)
        if m_days:
            days = int(m_days.group(1))
            if days <= 1:
                return "1_day", True
            if days <= 3:
                return "2_3_days", True
            if days <= 7:
                return "4_7_days", True
            return "gt_7_days", True

        if any(p in lower for p in ("today", "since morning", "aaj", "subah se", "kal rat", "yesterday", "कल से", "आज से", "1 day")):
            return "1_day", True
        if any(p in lower for p in ("few days", "couple of days", "2-3 days", "do teen din")):
            return "2_3_days", True

        return "2_3_days", False

    def _is_negated_in_clause(self, norm_clause: str, match_start: int, match_end: int) -> bool:
        prefix = norm_clause[max(0, match_start - 28) : match_start]
        suffix = norm_clause[match_end : min(len(norm_clause), match_end + 20)]
        padded_prefix = f" {prefix} "
        if any(cue in padded_prefix for cue in NEGATION_CUES):
            return True
        if any(cue in suffix for cue in POST_NEGATION_CUES):
            return True
        return False

    def extract(self, text: str) -> ExtractionResult:
        duration_bucket, duration_explicit = self.extract_duration(text)
        clauses = [self._normalize(c) for c in CLAUSE_SPLIT_RE.split(text) if c.strip()]
        if not clauses:
            clauses = [self._normalize(text)]

        confirmed: list[str] = []
        negated: list[str] = []

        for clause in clauses:
            if not clause:
                continue
            matched_spans: list[tuple[int, int]] = []
            clause_matched_ids: set[str] = set()

            # 1. Exact phrase matching (longest first)
            for phrase, sym_id, _ in self.phrase_index:
                if len(phrase) < 3:
                    continue
                pattern = rf"(?<!\w){re.escape(phrase)}(?!\w)"
                for m in re.finditer(pattern, clause):
                    start, end = m.span()
                    if any(not (end <= s or start >= e) for s, e in matched_spans):
                        continue
                    matched_spans.append((start, end))
                    clause_matched_ids.add(sym_id)
                    if self._is_negated_in_clause(clause, start, end):
                        if sym_id not in negated:
                            negated.append(sym_id)
                    else:
                        if sym_id not in confirmed:
                            confirmed.append(sym_id)

            # 2. Bounded fuzzy n-gram matching for typos (ASCII clauses only, high threshold)
            # Only evaluate windows that do NOT overlap spans already matched by exact phrases
            if clause.isascii():
                word_matches = list(re.finditer(r"\S+", clause))
                for n in (3, 2, 1):
                    if len(word_matches) < n:
                        continue
                    for i in range(len(word_matches) - n + 1):
                        w_start = word_matches[i].start()
                        w_end = word_matches[i + n - 1].end()
                        if any(not (w_end <= s or w_start >= e) for s, e in matched_spans):
                            continue
                        window = clause[w_start:w_end]
                        if len(window) < 5:
                            continue
                        best_id = None
                        best_ratio = 0.0
                        for phrase, sym_id, is_rf in self.phrase_index:
                            if not phrase.isascii() or sym_id in clause_matched_ids:
                                continue
                            if abs(len(phrase) - len(window)) > 3:
                                continue
                            ratio = difflib.SequenceMatcher(None, window, phrase).ratio()
                            min_thresh = 0.92 if is_rf else 0.86
                            if ratio >= min_thresh and ratio > best_ratio:
                                best_ratio = ratio
                                best_id = sym_id
                        if best_id:
                            clause_matched_ids.add(best_id)
                            matched_spans.append((w_start, w_end))
                            if self._is_negated_in_clause(clause, w_start, w_end):
                                if best_id not in negated:
                                    negated.append(best_id)
                            elif best_id not in confirmed:
                                confirmed.append(best_id)

        # If a symptom was later explicitly confirmed, remove from negated and vice-versa
        confirmed_final = [s for s in confirmed if s not in negated]
        # Avoid redundant mild_fever when high_fever is already confirmed
        if "high_fever" in confirmed_final and "mild_fever" in confirmed_final:
            confirmed_final.remove("mild_fever")
        return ExtractionResult(
            confirmed_symptoms=confirmed_final,
            negated_symptoms=negated,
            duration_bucket=duration_bucket,
            duration_explicit=duration_explicit,
        )
