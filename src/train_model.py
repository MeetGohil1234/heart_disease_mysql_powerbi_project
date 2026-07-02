import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    roc_curve,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "heart.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
MODEL_PATH = OUTPUT_DIR / "best_model.joblib"

FEATURE_COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
    "thalach", "exang", "oldpeak", "slope", "ca", "thal"
]
TARGET_COLUMN = "target"

def evaluate_model(name, model, X_train, X_test, y_train, y_test):
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    if hasattr(model, "predict_proba"):
        y_prob = model.predict_proba(X_test)[:, 1]
    else:
        scores = model.decision_function(X_test)
        y_prob = (scores - scores.min()) / (scores.max() - scores.min())

    metrics = {
        "model_name": name,
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred),
        "recall": recall_score(y_test, y_pred),
        "f1_score": f1_score(y_test, y_pred),
        "roc_auc": roc_auc_score(y_test, y_prob),
    }
    return metrics, y_pred, y_prob

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    X_train, X_test, y_train, y_test, train_idx, test_idx = train_test_split(
        X, y, df.index,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    logistic_pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000, random_state=42))
    ])

    random_forest = RandomForestClassifier(
        n_estimators=300,
        max_depth=8,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42
    )

    comparison_rows = []

    log_metrics, log_pred, log_prob = evaluate_model(
        "Logistic Regression", logistic_pipeline, X_train, X_test, y_train, y_test
    )
    comparison_rows.append(log_metrics)

    rf_metrics, rf_pred, rf_prob = evaluate_model(
        "Random Forest", random_forest, X_train, X_test, y_train, y_test
    )
    comparison_rows.append(rf_metrics)

    comparison_df = pd.DataFrame(comparison_rows).sort_values("roc_auc", ascending=False)
    comparison_df.to_csv(OUTPUT_DIR / "model_comparison.csv", index=False)

    best_name = comparison_df.iloc[0]["model_name"]
    if best_name == "Random Forest":
        best_model = random_forest
        y_pred = rf_pred
        y_prob = rf_prob
    else:
        best_model = logistic_pipeline
        y_pred = log_pred
        y_prob = log_prob

    joblib.dump(best_model, MODEL_PATH)

    metrics = comparison_df.iloc[0].to_dict()
    with open(OUTPUT_DIR / "metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    cm = confusion_matrix(y_test, y_pred)
    cm_df = pd.DataFrame(
        cm,
        index=["Actual 0", "Actual 1"],
        columns=["Predicted 0", "Predicted 1"]
    )
    cm_df.to_csv(OUTPUT_DIR / "confusion_matrix.csv")

    fpr, tpr, thresholds = roc_curve(y_test, y_prob)
    roc_df = pd.DataFrame({
        "fpr": fpr,
        "tpr": tpr,
        "threshold": thresholds
    })
    roc_df.to_csv(OUTPUT_DIR / "roc_curve_points.csv", index=False)

    if best_name == "Random Forest":
        importances = pd.DataFrame({
            "feature": FEATURE_COLUMNS,
            "importance": best_model.feature_importances_
        }).sort_values("importance", ascending=False)
    else:
        coef = best_model.named_steps["model"].coef_[0]
        importances = pd.DataFrame({
            "feature": FEATURE_COLUMNS,
            "importance": np.abs(coef)
        }).sort_values("importance", ascending=False)
    importances.to_csv(OUTPUT_DIR / "feature_importance.csv", index=False)

    predictions_df = X_test.copy()
    predictions_df["source_row_number"] = test_idx + 1
    predictions_df["actual_target"] = y_test.values
    predictions_df["predicted_target"] = y_pred
    predictions_df["prediction_probability"] = y_prob
    predictions_df["split_type"] = "test"
    predictions_df["model_name"] = best_name
    predictions_df.to_csv(OUTPUT_DIR / "predictions.csv", index=False)

    print("Training complete")
    print(f"Best model: {best_name}")
    print(f"Outputs saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
