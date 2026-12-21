Credit Card Fraud Detection

Project Overview

An intelligent Credit Card Fraud Detection system using Python and Machine Learning to identify suspicious transactions and detect fraudulent activities.

Technologies Used

- Python
- Machine Learning
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

Project Structure

- dataset/ – Dataset files
- models/ – Trained ML models
- fraud_detection.py – Model training and prediction
- requirements.txt – Required Python libraries

Features

- Fraud transaction detection
- Machine Learning model training
- Model evaluation
- Confusion Matrix
- Fraud prediction

How to Run

1. Install Python.
2. Install required libraries:
   "pip install -r requirements.txt"
3. Add the dataset in the dataset folder.
4. Run:
   "python fraud_detection.py"

Project Status

Machine Learning Model Training Completed.

Dataset

Kaggle varun "Credit Card Fraud Detection" (ULB) dataset download kara ani dataset/ folder madhe creditcard.csv mhanun thev.

Results

Test set: 56,962 transactions

Confusion Matrix:

|                | Predicted Normal | Predicted Fraud |
|----------------|------------------|-----------------|
| Actual Normal  | 55478            | 1386            |
| Actual Fraud   | 8                | 90              |

- Fraud Recall: ~92% (90 of 98 frauds detected)
- Fraud Precision: ~6% (many false alarms)
- Note: Dataset is highly imbalanced (0.17% fraud), so accuracy alone is misleading.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)

import joblib

# Step 1: Load Dataset
data = pd.read_csv("dataset/creditcard.csv")

print("Dataset Loaded Successfully!")
print(data.head())

# Step 2: Check Dataset Information
print("\nDataset Shape:", data.shape)
print("\nMissing Values:")
print(data.isnull().sum())

# Step 3: Check Fraud and Genuine Transactions
print("\nTransaction Distribution:")
print(data["Class"].value_counts())

# Step 4: Separate Features and Target
X = data.drop("Class", axis=1)
y = data["Class"]

# Step 5: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Step 6: Scale Amount and Time
scaler = StandardScaler()

X_train = X_train.copy()
X_test = X_test.copy()

X_train[["Time", "Amount"]] = scaler.fit_transform(X_train[["Time", "Amount"]])
X_test[["Time", "Amount"]] = scaler.transform(X_test[["Time", "Amount"]])

# Step 7: Train and Evaluate Models
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, class_weight="balanced", n_jobs=-1, random_state=42
    ),
}

results = {}

for name, clf in models.items():
    print(f"\n===== {name} =====")
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)

    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    results[name] = {
        "Precision": precision_score(y_test, y_pred),
        "Recall": recall_score(y_test, y_pred),
        "F1": f1_score(y_test, y_pred),
    }

    joblib.dump(clf, f"models/{name.replace(' ', '_').lower()}.pkl")

# Step 8: Compare Models
print("\n===== Comparison =====")
print(pd.DataFrame(results).T.round(2))

# Step 9: Save Scaler
joblib.dump(scaler, "models/scaler.pkl")

print("\nModels Saved Successfully!")