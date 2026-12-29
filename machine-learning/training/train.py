"""Train and evaluate a fraud classifier from the ULB creditcard.csv dataset."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, average_precision_score
from sklearn.base import clone

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "machine-learning" / "dataset" / "creditcard.csv"
OUT = ROOT / "machine-learning" / "saved_models"
REPORTS = ROOT / "machine-learning" / "evaluation"
OUT.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)

def main():
    if not DATA.exists():
        raise SystemExit(f"Dataset missing: {DATA}\nDownload the anonymized ULB/Kaggle creditcard.csv and place it in machine-learning/dataset/.")
    df = pd.read_csv(DATA)
    if "Class" not in df:
        raise SystemExit("Dataset must contain target column 'Class'.")
    X, y = df.drop(columns="Class"), df["Class"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    numeric = list(X.columns)
    pre = ColumnTransformer([("numeric", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scale", StandardScaler())
    ]), numeric)])
    candidates = {
        "LogisticRegression": LogisticRegression(max_iter=1500, class_weight="balanced"),
        "RandomForest": RandomForestClassifier(n_estimators=250, min_samples_leaf=2,
            class_weight="balanced_subsample", n_jobs=-1, random_state=42),
        "HistGradientBoosting": HistGradientBoostingClassifier(max_iter=150, learning_rate=0.08, random_state=42)
    }
    results, best_name, best_pipe, best_ap = {}, None, None, -1
    for name, estimator in candidates.items():
        pipe = Pipeline([("preprocess", clone(pre)), ("classifier", estimator)])
        pipe.fit(X_train, y_train)
        probs = pipe.predict_proba(X_test)[:, 1]
        preds = (probs >= 0.5).astype(int)
        report = classification_report(y_test, preds, output_dict=True, zero_division=0)
        results[name] = {
            "precision_fraud": report["1"]["precision"],
            "recall_fraud": report["1"]["recall"],
            "f1_fraud": report["1"]["f1-score"],
            "roc_auc": roc_auc_score(y_test, probs),
            "average_precision": average_precision_score(y_test, probs),
            "confusion_matrix": confusion_matrix(y_test, preds).tolist()
        }
        if results[name]["average_precision"] > best_ap:
            best_name, best_pipe, best_ap = name, pipe, results[name]["average_precision"]
    joblib.dump(best_pipe, OUT / "fraud_pipeline.joblib")
    (REPORTS / "model_metrics.json").write_text(json.dumps({"selected_model": best_name, "models": results}, indent=2))
    print(f"Selected {best_name}; model saved to {OUT / 'fraud_pipeline.joblib'}")
    print(json.dumps(results[best_name], indent=2))

if __name__ == "__main__":
    main()
