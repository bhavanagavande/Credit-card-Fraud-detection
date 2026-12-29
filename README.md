# FraudShield AI – Intelligent Fraud Detection Platform

An educational full-stack credit-card fraud analytics project. It combines a React dashboard, Flask REST API, SQLite persistence, JWT authentication and a reproducible scikit-learn training pipeline.

> **Important:** This is a diploma-project prototype, not a production payment-security service. The quick-check UI currently fills anonymized PCA features with zeroes; meaningful predictions require feature values generated with the same schema and preprocessing assumptions as the training dataset. Never enter real card numbers, CVV, PINs or passwords into transaction fields.

## Architecture

- `frontend/`: React + Vite dashboard, Recharts visualizations and API client.
- `backend/`: Flask API, JWT authentication, SQLAlchemy models and transaction endpoints.
- `machine-learning/`: dataset location, training script, saved model output and evaluation metrics.
- `legacy_backup/`: notes preserving the fact that the uploaded starter had a vanilla HTML/JS UI and earlier Flask/ML scripts.

## Requirements

- Python 3.10+
- Node.js 18+
- npm
- An anonymized ULB/Kaggle `creditcard.csv` dataset for training

## Setup

### 1. Backend

Windows PowerShell:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe app.py` instead. Do not commit `.env`.

### 2. Train the ML model

Download the anonymized ULB credit-card fraud dataset from its legitimate Kaggle source. Put `creditcard.csv` in `machine-learning/dataset/`.

From repository root:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
cd ..
python machine-learning/training/train.py
```

The training script creates `machine-learning/saved_models/fraud_pipeline.joblib` and `machine-learning/evaluation/model_metrics.json`. It uses a stratified holdout split, fits preprocessing only on training data, and compares models using average precision because fraud classes are highly imbalanced.

### 3. Frontend

In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite URL, normally `http://localhost:5173`. The Flask API runs at `http://127.0.0.1:5000`.

## Current functionality

- User registration and login with password hashing and JWT access tokens.
- Protected prediction endpoint and per-user transaction history.
- Dashboard summary calculated from saved predictions.
- CSV/model training pipeline with metrics output.
- Responsive dark security dashboard and interactive demo trend chart.
- Clear API response when the trained model has not yet been generated.

## Important model input note

The reference ULB dataset has `Time`, `Amount`, and anonymized `V1`–`V28` features. It does not contain merchant category, cardholder location, or transaction type. The current manual UI is therefore a **quick-check demonstration**, not a realistic complete transaction feature form. For reliable evaluation, extend the interface to accept an anonymized dataset row or build a documented synthetic feature generator. Do not claim a meaningful prediction from zero-filled PCA features.

## API endpoints

- `GET /api/health`
- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/auth/me` (JWT)
- `GET /api/model/status`
- `POST /api/predict` (JWT)
- `GET /api/transactions` (JWT)
- `GET /api/admin/summary` (JWT)

## Security and limitations

- Use environment secrets outside source control.
- Use HTTPS and a production WSGI server before any deployment.
- Add rate limiting, CSRF strategy for cookie auth, audit logging, password reset delivery and admin authorization before production.
- Current JWTs are stored in browser localStorage for the student prototype; this is not the preferred storage design for a high-security production banking application.
- No real payment credentials should ever be collected or stored.

## GitHub

Commit source files, but do not commit datasets, model binaries, `.env`, database files, virtual environments or `node_modules`.
