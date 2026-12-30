# Credit Card Fraud Detection

## Project Overview

An intelligent Credit Card Fraud Detection system using Python and Machine Learning to identify suspicious transactions and detect fraudulent activities.

## Technologies Used

- Python
- Machine Learning
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Project Structure

- dataset/ – Dataset files
- models/ – Trained ML models
- fraud_detection.py – Model training and prediction
- requirements.txt – Required Python libraries

## Features

- Fraud transaction detection
- Machine Learning model training
- Model evaluation
- Confusion Matrix
- Fraud prediction
- Comparison of Logistic Regression and Random Forest

## How to Run

1. Install Python.
2. Install required libraries:

   ```
   pip install -r requirements.txt
   ```

3. Download the dataset (see Dataset section) and create a dataset folder and place it there.
4. Run:

   ```
   python fraud_detection.py
   python app.py
   ```

5. Open http://127.0.0.1:5000 and upload a CSV with the same columns as the dataset.

## Dataset

Download the "Credit Card Fraud Detection" dataset (ULB) from Kaggle and place creditcard.csv in the dataset/ folder.

## Results

Test set: 56,962 transactions

### Logistic Regression: Confusion Matrix

| | Predicted Normal | Predicted Fraud |
|---|---|---|
| Actual Normal | 55478 | 1386 |
| Actual Fraud | 8 | 90 |

- Fraud Recall: ~92% (90 of 98 frauds detected)
- Fraud Precision: ~6% (many false alarms)
- Note: Dataset is highly imbalanced (0.17% fraud), so accuracy alone is misleading.

## Model Comparison

| Model | Precision | Recall | F1 |
|---|---|---|---|
| Logistic Regression | 0.06 | 0.92 | 0.11 |
| Random Forest | 0.91 | 0.79 | 0.84 |

Random Forest gives far fewer false alarms (precision 0.91 vs 0.06) while still catching most frauds (recall 0.79), so it has the best overall F1 score (0.84).

## Project Status

Machine Learning Model Training Completed.
## Web Application
- Flask backend with CSV upload
- Summary cards, fraud share chart and top fraud amounts
- Search, filter, sort, dark mode and report download
- Demo button that uses sample rows from the dataset
