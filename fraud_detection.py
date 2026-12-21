import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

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

X_train[["Time", "Amount"]] = scaler.fit_transform(
    X_train[["Time", "Amount"]]
)

X_test[["Time", "Amount"]] = scaler.transform(
    X_test[["Time", "Amount"]]
)

# Step 7: Train Machine Learning Model
model = LogisticRegression(max_iter=1000, class_weight="balanced")

model.fit(X_train, y_train)

print("\nModel Training Completed!")

# Step 8: Make Predictions
y_pred = model.predict(X_test)

# Step 9: Evaluate Model
print("\nAccuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Step 10: Save Model
joblib.dump(model, "models/fraud_detection_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("\nModel Saved Successfully!")