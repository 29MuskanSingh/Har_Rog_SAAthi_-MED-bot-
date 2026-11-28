# 🩺 HAR-ROG SATHI (MedBot) — AI Health Guidance & Disease Awareness System

![Python](https://img.shields.io/badge/Python-3.10%2B-0EA58C?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-0F766E?style=flat-square&logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Custom%20ML-F59E0B?style=flat-square&logo=scikitlearn&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Session%20Persistence-163B36?style=flat-square&logo=sqlite&logoColor=white)
![Multilingual](https://img.shields.io/badge/Languages-EN%20%7C%20%E0%A4%B9%E0%A4%BF%E0%A4%82%E0%A4%A6%E0%A5%80%20%7C%20Hinglish-FB7185?style=flat-square)

**HAR-ROG SATHI (MedBot)** is a full-stack, self-hosted conversational healthcare guidance and preventive disease awareness web application. Built with **zero external LLM API dependencies**, it combines a custom-trained **4-stage clinical ML & NLP pipeline** with a warm, bilingual (**English / Hindi / Hinglish**) interactive web interface designed for primary health accessibility.

> **Educational Guardrail:** HAR-ROG SATHI is an educational health awareness and preliminary triage tool. It does **not** provide a medical diagnosis or replace a licensed physician.

---

## ✨ Key Highlights

- **100% Self-Hosted Custom ML Engine:** Trained locally on **4,200** multilingual samples spanning **30** primary-care & Indian public-health conditions and **56** clinical symptoms—zero paid API keys required.
- **Multilingual & Negation-Aware NLP (`EN / हिंदी / Hinglish`):** Extracts symptoms, duration (`1_day` to `gt_7_days`), and typos while separating active symptoms from explicitly ruled-out ones (e.g., *"no chest pain"* / *"seene mein dard nahi hai"*).
- **Entropy-Driven Active Triage:** Uses Shannon information gain over training priors (`entropy_priors.joblib`) to ask the 2 most distinguishing clarifying questions via one-tap quick-reply chips when initial symptoms overlap.
- **Clinical Safety & OTC Guardrails:**
  - Immediate **Emergency Red-Flag Interceptor** with Indian helplines (**112**, **108**, **104**, **14416 Tele-MANAS**).
  - Condition-specific medication safety alerts (e.g., warning against Ibuprofen/Aspirin NSAIDs in suspected Dengue, and never prescribing antibiotics or dosages).
  - Urgency adjustment using **Patient Context** (age group, pregnancy, chronic conditions like diabetes, hypertension, asthma).
- **Voice I/O & Doctor Visit Summary:** Browser Web Speech API (`en-IN` / `hi-IN`) voice input & read-aloud, persistent SQLite session history, and a printable/copyable **Pre-Consultation Summary** for clinic visits.
- **Searchable Bilingual Disease Hub & Live Model Insights:** Myths vs. Facts, prevention checklists, and live ML benchmark tables directly inside the app.

---

## 🧠 System & ML Pipeline Architecture

```mermaid
flowchart LR
    U["User Input (EN / HI / Hinglish / Voice)"] --> NLP["1. Multilingual NLP & Negation Extractor"]
    NLP --> RF{"2. Deterministic Red-Flag Check"}
    RF -- "Critical Symptom Active" --> EM["Emergency Alert (112 / 108)"]
    RF -- "Safe to Triage" --> ML["3. Hybrid ML Classifiers (Symptom + Dual TF-IDF)"]
    ML --> IG{"Ambiguous Top-2?"}
    IG -- "Yes" --> Q["4. Shannon-Entropy Follow-Up Chips"]
    IG -- "No" --> TR["GradientBoosting Triage + Context Modifiers"]
    TR --> CARD["Structured Triage Card + OTC Safety + Hub Link"]
```

---

## 📊 Custom ML Benchmarks (`ml/train_models.py`)

Trained using a strict **80/20 stratified split prior to fitting** vectorizers/scalers (zero data leakage) and evaluated with **5-fold Stratified Cross-Validation** on `4,200` samples (`3,360` train / `840` unseen test):

### 1. Symptom-to-Disease Classifier Benchmark
| Model | 5-Fold CV Macro-F1 | Test Accuracy | Test Macro-F1 | Top-3 Accuracy | Log Loss |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **LogisticRegression (L2)** ★ | **0.9373 ± 0.0091** | **94.29%** | **94.27%** | **99.88%** | **0.1623** |
| Calibrated LinearSVC | 0.9364 ± 0.0098 | 93.57% | 93.50% | 99.88% | 0.2067 |
| RandomForest (250 trees) | 0.9073 ± 0.0096 | 91.31% | 91.19% | 99.76% | 0.6226 |
| ComplementNB (Baseline) | 0.8583 ± 0.0166 | 86.90% | 86.27% | 99.17% | 1.9132 |

### 2. Auxiliary Multilingual Free-Text Classifier (`Dual Word+Char TF-IDF + LogisticRegression`)
- **Overall Test:** Accuracy `87.98%` | Macro-F1 `87.91%` | Top-3 Accuracy `99.17%`
- **Language Slice Macro-F1:** English `85.41%` (`408` samples) · Hinglish `90.38%` (`248` samples) · Hindi `88.28%` (`184` samples)

### 3. Clinical Triage Urgency (`GradientBoosting`)
- **Test Accuracy:** `100.0%` | **Macro-F1:** `1.00` | **High-Urgency Recall:** `100.0%` (`0` missed high-urgency test cases across `low: 304`, `moderate: 413`, `high: 123`)

---

## 🗂️ Project Structure

```text
har-rog-sathi/
├── ml/
│   ├── data/
│   │   ├── clinical_kb.json             # 56 bilingual symptoms, synonyms, 30 diseases & safety rules
│   │   └── training_dataset.csv         # Generated 4,200-sample EN/HI/Hinglish dataset
│   ├── artifacts/
│   │   ├── symptom_disease_model.joblib # Selected L2 LogisticRegression disease classifier
│   │   ├── text_disease_model.joblib    # Dual Word+Char TF-IDF multilingual classifier
│   │   ├── triage_model.joblib          # GradientBoosting clinical urgency scorer
│   │   ├── entropy_priors.joblib        # Training-split conditional priors for follow-up selection
│   │   └── model_metrics.json           # Full CV, test, slice & confusion-matrix metrics
│   ├── build_dataset.py                 # Balanced & noisy multilingual dataset builder
│   └── train_models.py                  # Multi-model CV benchmarking & artifact export
├── backend/
│   ├── __init__.py
│   ├── main.py                          # FastAPI app, REST endpoints & static UI serving
│   ├── database.py                      # SQLite persistence (sessions, state, messages)
│   ├── schemas.py                       # Strict Pydantic v2 schemas
│   ├── nlp_extractor.py                 # Clause-level negation, typo & duration extractor
│   ├── triage_engine.py                 # Hybrid inference + entropy follow-ups + safety guardrails
│   └── data/
│       └── diseases.json                # Bilingual Disease Awareness & Prevention Hub data
├── frontend/
│   ├── index.html                       # Landing page, About Us, Chat, Disease Hub & Model Insights
│   ├── styles.css                       # Cheerful healthcare companion UI, animations & responsive CSS
│   └── app.js                           # Dynamic API integration, Voice I/O, i18n (EN/HI) & summaries
├── tests/
│   ├── __init__.py
│   ├── test_nlp_extractor.py            # Negation, Hinglish, Hindi, typo & duration tests
│   ├── test_triage_engine.py            # Emergency red-flag, Dengue NSAID & clarification tests
│   └── test_api.py                      # FastAPI + SQLite end-to-end integration tests
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🔌 REST API Endpoints

| Method & Path | Description |
| :--- | :--- |
| `GET /api/health` | Service status, disease/symptom ontology counts |
| `POST /api/chat` | Stateful multi-turn symptom extraction, triage & SQLite logging |
| `POST /api/preview` | Stateless live ML inference for interactive landing previews |
| `PATCH /api/sessions/{id}/context` | Persists patient age group, pregnancy & chronic condition modifiers |
| `GET /api/sessions` | Lists saved consultations with last triage status |
| `GET /api/history/{id}` | Retrieves full session state and structured message cards |
| `DELETE /api/history/{id}` | Deletes a consultation session for user privacy |
| `GET /api/summary/{id}?language=en\|hi` | Generates bilingual pre-consultation Doctor Visit Summary |
| `GET /api/diseases` | Returns bilingual Disease Awareness & Prevention Hub records |
| `GET /api/model-insights` | Serves live training/benchmark/confusion-matrix metrics JSON |

---

## 🚀 Local Setup & Run Instructions

### 1. Clone the Repository & Create a Virtual Environment
```bash
git clone https://github.com/29MuskanSingh/Har_Rog_SAAthi_-MED-bot-.git
cd Har_Rog_SAAthi_-MED-bot-

python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 2. (Optional) Re-generate Dataset & Re-train ML Models
Pre-trained `.joblib` artifacts are already included in `ml/artifacts/`, or you can re-run training locally:
```bash
python ml/build_dataset.py
python ml/train_models.py
```

### 3. Run Automated Safety, NLP & API Tests
```bash
pytest -v
```

### 4. Start the Web Application
```bash
uvicorn backend.main:app --reload --port 8000
```
Open **http://127.0.0.1:8000** in your browser *(if port `8000` is occupied, pass `--port 8008`)*.

---

## ⚠️ Medical Disclaimer

HAR-ROG SATHI is built solely for **educational health awareness and preliminary guidance**. It does not diagnose medical conditions, prescribe medications, or replace evaluation by a qualified healthcare professional. In any medical emergency, contact **112** (National Emergency) or **108** (Ambulance) immediately.
