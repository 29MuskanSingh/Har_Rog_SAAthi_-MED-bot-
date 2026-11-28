"""
Builds a realistic, clinically grounded, multilingual (EN / HI / Hinglish) training dataset
for HAR-ROG SATHI from `ml/data/clinical_kb.json`.

Design goals to prevent trivial overfitting and test real generalization:
1. Generates diverse symptom subsets (partial presentations, noisy extra symptoms, typos).
2. Generates natural-language patient queries in English, Hindi (Devanagari), and Hinglish.
3. Explicitly includes negated symptoms in text so the NLP extractor + classifier learn realistic phrasing.
4. Saves both structured features and text queries to `ml/data/training_dataset.csv`.
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any

import pandas as pd

SEED = 42
SAMPLES_PER_DISEASE = 140  # 30 diseases * 140 = 4,200 realistic multi-lingual samples

ROOT_DIR = Path(__file__).resolve().parent
KB_PATH = ROOT_DIR / "data" / "clinical_kb.json"
OUT_CSV = ROOT_DIR / "data" / "training_dataset.csv"

EN_INTROS = [
    "I have",
    "I've been having",
    "Experiencing",
    "Suffering from",
    "Since morning I have",
    "For the past 2 days I have",
    "Doctor I feel",
    "My symptoms are",
]

HI_INTROS = [
    "मुझे",
    "पिछले 2 दिन से मुझे",
    "कल से मुझे",
    "लगता है मुझे",
    "मेरी समस्या है",
]

HINGLISH_INTROS = [
    "mujhe",
    "2 din se mujhe",
    "kal se",
    "yaar mujhe",
    "sir mujhe",
]

EN_CONNECTORS = [", ", " and ", " along with ", " plus "]
HI_CONNECTORS = [", ", " और ", " के साथ "]
HINGLISH_CONNECTORS = [", ", " aur ", " ke sath "]

AGE_GROUPS = ["child", "adult", "elderly"]
DURATION_BUCKETS = ["1_day", "2_3_days", "4_7_days", "gt_7_days"]


def load_kb() -> dict[str, Any]:
    with KB_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def pick_synonym(symptom: dict[str, Any], lang: str, rng: random.Random) -> str:
    syns = symptom["synonyms"]
    if lang == "hi":
        deva = [s for s in syns if any("\u0900" <= ch <= "\u097f" for ch in s)]
        return rng.choice(deva) if deva else symptom["label_hi"]
    if lang == "hinglish":
        hinglish_hints = ("dard", "bukhar", "khansi", "peshab", "khujli", "chakkar", "ulti", "saans", "pet", "aankh", "naak", "gale", "pasina", "thand", "kamzori", "pitti", "daad", "kabz", "behosh", "khoon")
        hing = [s for s in syns if any(k in s.lower() for k in hinglish_hints) and not any("\u0900" <= ch <= "\u097f" for ch in s)]
        return rng.choice(hing) if hing else rng.choice(syns)
    en_syns = [s for s in syns if s.isascii()]
    return rng.choice(en_syns) if en_syns else symptom["label_en"]


def maybe_inject_typo(text: str, rng: random.Random) -> str:
    """Occasionally inject realistic keyboard typo in ASCII words to test robustness."""
    if rng.random() > 0.15 or not text.isascii():
        return text
    words = text.split()
    candidates = [i for i, w in enumerate(words) if len(w) >= 5 and w.isalpha()]
    if not candidates:
        return text
    idx = rng.choice(candidates)
    w = words[idx]
    pos = rng.randint(1, len(w) - 2)
    # Swap adjacent characters or drop one
    if rng.random() < 0.5:
        words[idx] = w[:pos] + w[pos + 1] + w[pos] + w[pos + 2 :]
    else:
        words[idx] = w[:pos] + w[pos + 1 :]
    return " ".join(words)


def build_dataset() -> pd.DataFrame:
    rng = random.Random(SEED)
    kb = load_kb()
    symptoms_by_id = {s["id"]: s for s in kb["symptoms"]}
    all_non_rf_ids = [s["id"] for s in kb["symptoms"] if not s["is_red_flag"]]
    diseases = kb["diseases"]

    rows: list[dict[str, Any]] = []

    for disease in diseases:
        core = disease["core_symptoms"]
        secondary = disease["secondary_symptoms"]

        for i in range(SAMPLES_PER_DISEASE):
            lang = rng.choices(["en", "hinglish", "hi"], weights=[0.50, 0.28, 0.22])[0]

            # Sample realistic subset of core symptoms (at least 1, usually 2..len(core))
            min_core = 1 if len(core) == 1 else min(2, len(core))
            k_core = rng.randint(min_core, len(core))
            chosen_core = rng.sample(core, k_core)

            # Sample 0..2 secondary symptoms
            chosen_sec: list[str] = []
            if secondary:
                k_sec = rng.randint(0, min(2, len(secondary)))
                chosen_sec = rng.sample(secondary, k_sec)

            # Inject mild clinical noise (15% chance of 1 unrelated non-red-flag symptom)
            noise: list[str] = []
            if rng.random() < 0.15:
                pool = [sid for sid in all_non_rf_ids if sid not in chosen_core and sid not in chosen_sec]
                if pool:
                    noise = [rng.choice(pool)]

            active_ids = list(dict.fromkeys(chosen_core + chosen_sec + noise))

            # Build natural language phrasing
            phrases = [pick_synonym(symptoms_by_id[sid], lang, rng) for sid in active_ids]
            rng.shuffle(phrases)

            if lang == "hi":
                intro = rng.choice(HI_INTROS)
                conn = rng.choice(HI_CONNECTORS)
                body = conn.join(phrases)
                query = f"{intro} {body} है।"
            elif lang == "hinglish":
                intro = rng.choice(HINGLISH_INTROS)
                conn = rng.choice(HINGLISH_CONNECTORS)
                body = conn.join(phrases)
                query = f"{intro} {body} ho raha hai"
            else:
                intro = rng.choice(EN_INTROS)
                conn = rng.choice(EN_CONNECTORS)
                body = conn.join(phrases)
                query = f"{intro} {body}."

            # 12% chance to include an explicit negation (to avoid false positives in text models)
            if rng.random() < 0.12:
                neg_pool = [sid for sid in all_non_rf_ids if sid not in active_ids]
                if neg_pool:
                    neg_sym = symptoms_by_id[rng.choice(neg_pool)]
                    neg_phrase = pick_synonym(neg_sym, lang, rng)
                    if lang == "hi":
                        query += f" लेकिन {neg_phrase} नहीं है।"
                    elif lang == "hinglish":
                        query += f" par {neg_phrase} nahi hai"
                    else:
                        query += f" No {neg_phrase}."

            query = maybe_inject_typo(query, rng)

            age_group = rng.choices(AGE_GROUPS, weights=[0.18, 0.62, 0.20])[0]
            duration_bucket = rng.choices(DURATION_BUCKETS, weights=[0.25, 0.42, 0.23, 0.10])[0]
            has_chronic = rng.choices([0, 1], weights=[0.78, 0.22])[0]

            # Compute clinically consistent triage label
            has_rf = any(symptoms_by_id[sid]["is_red_flag"] for sid in active_ids)
            base = disease["base_triage"]
            if has_rf:
                triage_label = "high"
            elif base == "high":
                triage_label = "high"
            elif base == "moderate":
                if (age_group in ("child", "elderly") or has_chronic) and duration_bucket in ("4_7_days", "gt_7_days"):
                    triage_label = "high"
                else:
                    triage_label = "moderate"
            else:  # base == "low"
                if (age_group == "elderly" or has_chronic) and duration_bucket in ("4_7_days", "gt_7_days"):
                    triage_label = "moderate"
                elif duration_bucket == "gt_7_days":
                    triage_label = "moderate"
                else:
                    triage_label = "low"

            row: dict[str, Any] = {
                "sample_id": f"{disease['id']}_{i:03d}",
                "text": query,
                "language": lang,
                "age_group": age_group,
                "duration_bucket": duration_bucket,
                "has_chronic": has_chronic,
                "symptom_ids": "|".join(active_ids),
                "symptom_count": len(active_ids),
                "disease": disease["id"],
                "triage_level": triage_label,
            }
            for sid in symptoms_by_id:
                row[f"sym_{sid}"] = 1 if sid in active_ids else 0

            rows.append(row)

    df = pd.DataFrame(rows)
    df = df.sample(frac=1.0, random_state=SEED).reset_index(drop=True)
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_CSV, index=False, encoding="utf-8")
    print(f"Saved {len(df)} samples across {df['disease'].nunique()} diseases to {OUT_CSV}")
    print("Language split:\n", df["language"].value_counts().to_string())
    print("Triage split:\n", df["triage_level"].value_counts().to_string())
    return df


if __name__ == "__main__":
    build_dataset()
