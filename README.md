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