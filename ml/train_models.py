"""
ML Training, Benchmarking & Evaluation Pipeline for HAR-ROG SATHI.

Trains and benchmarks three complementary ML models strictly avoiding data leakage:
1. Structured Symptom -> Disease Classifier (4-model benchmark + 5-fold CV)
2. Multilingual Free-Text (EN/HI/Hinglish) -> Disease Classifier (with language slice analysis)
3. Clinical Triage Urgency Classifier (Low / Moderate / High)

Also computes Bayesian symptom-disease conditional probabilities from the training split
for the Information-Gain (Entropy) Follow-Up Question Engine.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    log_loss,
    top_k_accuracy_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.naive_bayes import ComplementNB
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import LinearSVC

SEED = 42
ROOT_DIR = Path(__file__).resolve().parent
DATA_CSV = ROOT_DIR / "data" / "training_dataset.csv"
KB_PATH = ROOT_DIR / "data" / "clinical_kb.json"
ARTIFACTS_DIR = ROOT_DIR / "artifacts"


def load_data() -> tuple[pd.DataFrame, dict[str, Any]]:
    df = pd.read_csv(DATA_CSV, encoding="utf-8")
    with KB_PATH.open("r", encoding="utf-8") as f:
        kb = json.load(f)
    # Basic data quality checks
    assert df["text"].notna().all(), "Missing text rows found"
    assert df["disease"].notna().all(), "Missing disease labels found"
    assert df["triage_level"].notna().all(), "Missing triage labels found"
    return df, kb


def compute_entropy_priors(
    X_sym_train: np.ndarray,
    y_train: np.ndarray,
    symptom_cols: list[str],
    classes: np.ndarray,
) -> dict[str, Any]:
    """
    Estimate smoothed P(symptom=1 | disease) and disease priors from the TRAINING split only.
    Used at runtime to select high-information-gain follow-up questions.
    """
    alpha = 1.0  # Laplace smoothing
    cond_probs = np.zeros((len(classes), len(symptom_cols)), dtype=np.float64)
    priors = np.zeros(len(classes), dtype=np.float64)

    for idx, cls in enumerate(classes):
        mask = y_train == cls
        n_cls = int(mask.sum())
        priors[idx] = n_cls / len(y_train)
        sym_counts = X_sym_train[mask].sum(axis=0)
        cond_probs[idx] = (sym_counts + alpha) / (n_cls + 2.0 * alpha)

    return {
        "classes": classes.tolist(),
        "symptom_ids": [c.replace("sym_", "") for c in symptom_cols],
        "priors": priors.tolist(),
        "cond_probs": cond_probs.tolist(),
    }


def benchmark_symptom_models(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
) -> tuple[Any, str, list[dict[str, Any]], dict[str, Any]]:
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)

    candidates = {
        "ComplementNB (Baseline)": ComplementNB(alpha=0.5),
        "LogisticRegression (L2)": LogisticRegression(max_iter=1500, C=2.0, random_state=SEED),
        "Calibrated LinearSVC": CalibratedClassifierCV(
            LinearSVC(C=1.0, random_state=SEED), cv=3, method="sigmoid"
        ),
        "RandomForest (250 trees)": RandomForestClassifier(
            n_estimators=250, max_depth=18, min_samples_leaf=2, random_state=SEED, n_jobs=-1
        ),
    }

    results: list[dict[str, Any]] = []
    trained_models: dict[str, Any] = {}

    for name, model in candidates.items():
        cv_f1 = cross_val_score(model, X_train, y_train, cv=cv, scoring="f1_macro", n_jobs=-1)
        t0 = time.perf_counter()
        model.fit(X_train, y_train)
        train_sec = time.perf_counter() - t0

        t1 = time.perf_counter()
        y_pred = model.predict(X_test)
        y_prob = model.predict_proba(X_test)
        inf_ms = ((time.perf_counter() - t1) / len(X_test)) * 1000.0

        acc = float(accuracy_score(y_test, y_pred))
        macro_f1 = float(f1_score(y_test, y_pred, average="macro"))
        top3 = float(top_k_accuracy_score(y_test, y_prob, k=3, labels=model.classes_))
        loss = float(log_loss(y_test, y_prob, labels=model.classes_))

        results.append(
            {
                "model": name,
                "cv_macro_f1_mean": round(float(cv_f1.mean()), 4),
                "cv_macro_f1_std": round(float(cv_f1.std()), 4),
                "test_accuracy": round(acc, 4),
                "test_macro_f1": round(macro_f1, 4),
                "test_top3_accuracy": round(top3, 4),
                "test_log_loss": round(loss, 4),
                "train_seconds": round(train_sec, 3),
                "inference_ms_per_sample": round(inf_ms, 4),
            }
        )
        trained_models[name] = model

    # Prefer highest test_macro_f1, breaking ties by top3_accuracy and lower log_loss
    results.sort(
        key=lambda r: (r["test_macro_f1"], r["test_top3_accuracy"], -r["test_log_loss"]),
        reverse=True,
    )
    best_name = results[0]["model"]
    best_model = trained_models[best_name]

    y_best_pred = best_model.predict(X_test)
    report = classification_report(y_test, y_best_pred, output_dict=True, zero_division=0)
    per_class = {
        k: {
            "precision": round(v["precision"], 3),
            "recall": round(v["recall"], 3),
            "f1": round(v["f1-score"], 3),
            "support": int(v["support"]),
        }
        for k, v in report.items()
        if k not in ("accuracy", "macro avg", "weighted avg")
    }

    return best_model, best_name, results, per_class


def train_text_model(
    text_train: pd.Series,
    y_train: np.ndarray,
    text_test: pd.Series,
    y_test: np.ndarray,
    lang_test: pd.Series,
) -> tuple[Pipeline, dict[str, Any]]:
    vectorizer = FeatureUnion(
        [
            ("word", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
            ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=3, sublinear_tf=True)),
        ]
    )
    pipe = Pipeline(
        [
            ("tfidf", vectorizer),
            ("clf", LogisticRegression(max_iter=1500, C=3.0, random_state=SEED)),
        ]
    )
    pipe.fit(text_train, y_train)

    y_pred = pipe.predict(text_test)
    y_prob = pipe.predict_proba(text_test)

    # Slice-based error analysis across English, Hinglish, and Hindi
    slice_metrics: dict[str, Any] = {}
    for lang in ("en", "hinglish", "hi"):
        mask = lang_test.values == lang
        if mask.sum() > 0:
            slice_metrics[lang] = {
                "samples": int(mask.sum()),
                "accuracy": round(float(accuracy_score(y_test[mask], y_pred[mask])), 4),
                "macro_f1": round(float(f1_score(y_test[mask], y_pred[mask], average="macro", zero_division=0)), 4),
            }

    metrics = {
        "model": "Dual TF-IDF (Word+Char) + LogisticRegression",
        "test_accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
        "test_macro_f1": round(float(f1_score(y_test, y_pred, average="macro")), 4),
        "test_top3_accuracy": round(float(top_k_accuracy_score(y_test, y_prob, k=3, labels=pipe.classes_)), 4),
        "language_slices": slice_metrics,
    }
    return pipe, metrics


def train_triage_model(
    df_train: pd.DataFrame,
    df_test: pd.DataFrame,
    symptom_cols: list[str],
    kb: dict[str, Any],
) -> tuple[Pipeline, dict[str, Any]]:
    disease_base_map = {d["id"]: d["base_triage"] for d in kb["diseases"]}
    sym_weights = {s["id"]: s["severity_weight"] for s in kb["symptoms"]}

    def build_triage_features(frame: pd.DataFrame) -> pd.DataFrame:
        out = pd.DataFrame(index=frame.index)
        out["age_group"] = frame["age_group"]
        out["duration_bucket"] = frame["duration_bucket"]
        out["disease_base_triage"] = frame["disease"].map(disease_base_map).fillna("moderate")
        out["has_chronic"] = frame["has_chronic"].astype(int)
        out["symptom_count"] = frame["symptom_count"].astype(int)

        # Compute max and sum symptom severity weight from symptom columns
        weights_vec = np.array([sym_weights[c.replace("sym_", "")] for c in symptom_cols])
        sym_mat = frame[symptom_cols].to_numpy(dtype=float)
        out["severity_sum"] = sym_mat @ weights_vec
        out["severity_max"] = (sym_mat * weights_vec).max(axis=1)
        return out

    X_tr = build_triage_features(df_train)
    X_te = build_triage_features(df_test)
    y_tr = df_train["triage_level"].to_numpy()
    y_te = df_test["triage_level"].to_numpy()

    cat_cols = ["age_group", "duration_bucket", "disease_base_triage"]
    num_cols = ["has_chronic", "symptom_count", "severity_sum", "severity_max"]

    pre = ColumnTransformer(
        [
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
            ("num", StandardScaler(), num_cols),
        ]
    )

    candidates = {
        "LogisticRegression": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=SEED),
        "RandomForest": RandomForestClassifier(n_estimators=200, max_depth=10, class_weight="balanced", random_state=SEED),
        "GradientBoosting": GradientBoostingClassifier(n_estimators=150, max_depth=4, random_state=SEED),
    }

    best_pipe = None
    best_name = ""
    best_f1 = -1.0
    triage_benchmarks: list[dict[str, Any]] = []

    for name, clf in candidates.items():
        pipe = Pipeline([("pre", pre), ("clf", clf)])
        pipe.fit(X_tr, y_tr)
        pred = pipe.predict(X_te)
        macro_f1 = float(f1_score(y_te, pred, average="macro"))
        acc = float(accuracy_score(y_te, pred))
        # High-urgency recall is critical in healthcare triage
        high_mask = y_te == "high"
        high_recall = float((pred[high_mask] == "high").mean()) if high_mask.sum() else 1.0
        triage_benchmarks.append(
            {
                "model": name,
                "test_accuracy": round(acc, 4),
                "test_macro_f1": round(macro_f1, 4),
                "high_urgency_recall": round(high_recall, 4),
            }
        )
        if (macro_f1, high_recall) > (best_f1, -1.0):
            best_f1 = macro_f1
            best_pipe = pipe
            best_name = name

    assert best_pipe is not None
    y_best = best_pipe.predict(X_te)
    labels_order = ["low", "moderate", "high"]
    cm = confusion_matrix(y_te, y_best, labels=labels_order).tolist()

    return best_pipe, {
        "selected_model": best_name,
        "benchmarks": triage_benchmarks,
        "confusion_matrix_labels": labels_order,
        "confusion_matrix": cm,
    }


def main() -> None:
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    df, kb = load_data()
    symptom_cols = [c for c in df.columns if c.startswith("sym_")]

    # Strict stratified split BEFORE fitting any preprocessing/models
    train_df, test_df = train_test_split(
        df, test_size=0.20, stratify=df["disease"], random_state=SEED
    )

    X_sym_train = train_df[symptom_cols].to_numpy(dtype=np.float32)
    X_sym_test = test_df[symptom_cols].to_numpy(dtype=np.float32)
    y_train = train_df["disease"].to_numpy()
    y_test = test_df["disease"].to_numpy()

    print("1/3 Benchmarking structured symptom-to-disease models...")
    sym_model, sym_best_name, sym_benchmarks, per_class = benchmark_symptom_models(
        X_sym_train, y_train, X_sym_test, y_test
    )

    print("2/3 Training multilingual free-text disease classifier...")
    text_model, text_metrics = train_text_model(
        train_df["text"], y_train, test_df["text"], y_test, test_df["language"]
    )

    print("3/3 Training clinical triage urgency model...")
    triage_model, triage_metrics = train_triage_model(train_df, test_df, symptom_cols, kb)

    entropy_priors = compute_entropy_priors(X_sym_train, y_train, symptom_cols, sym_model.classes_)

    # Persist artifacts
    joblib.dump(
        {"model": sym_model, "symptom_cols": symptom_cols},
        ARTIFACTS_DIR / "symptom_disease_model.joblib",
    )
    joblib.dump(text_model, ARTIFACTS_DIR / "text_disease_model.joblib")
    joblib.dump(triage_model, ARTIFACTS_DIR / "triage_model.joblib")
    joblib.dump(entropy_priors, ARTIFACTS_DIR / "entropy_priors.joblib")

    metrics_payload = {
        "dataset": {
            "total_samples": int(len(df)),
            "train_samples": int(len(train_df)),
            "test_samples": int(len(test_df)),
            "num_diseases": int(df["disease"].nunique()),
            "num_symptoms": len(symptom_cols),
            "languages": df["language"].value_counts().to_dict(),
        },
        "symptom_classifier": {
            "selected_model": sym_best_name,
            "benchmarks": sym_benchmarks,
            "per_class_sample_count": len(per_class),
            "lowest_f1_classes": sorted(
                [{"disease": k, **v} for k, v in per_class.items()],
                key=lambda x: x["f1"],
            )[:5],
        },
        "text_classifier": text_metrics,
        "triage_classifier": triage_metrics,
    }

    with (ARTIFACTS_DIR / "model_metrics.json").open("w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    print("\nTraining Complete!")
    print(f"Selected Symptom Classifier: {sym_best_name}")
    print(json.dumps(sym_benchmarks, indent=2))
    print("Text Classifier Metrics:", json.dumps(text_metrics, indent=2))
    print("Triage Classifier Metrics:", json.dumps(triage_metrics, indent=2))


if __name__ == "__main__":
    main()
