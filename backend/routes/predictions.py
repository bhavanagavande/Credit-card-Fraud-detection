import os
from pathlib import Path
import joblib
import pandas as pd
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import Transaction

predictions_bp = Blueprint("predictions", __name__)
MODEL = None
MODEL_ERROR = "Model is not trained yet. Follow the training steps in the README."

def get_model():
    global MODEL
    if MODEL is not None:
        return MODEL
    path = Path(os.getenv("MODEL_PATH", "../machine-learning/saved_models/fraud_pipeline.joblib"))
    if not path.is_absolute():
        path = (Path(__file__).resolve().parents[1] / path).resolve()
    if not path.exists():
        raise FileNotFoundError(MODEL_ERROR)
    MODEL = joblib.load(path)
    return MODEL

@predictions_bp.post("/predict")
@jwt_required()
def predict():
    data = request.get_json(silent=True) or {}
    try:
        model = get_model()
    except FileNotFoundError as exc:
        return jsonify(error=str(exc)), 503
    try:
        frame = pd.DataFrame([data["features"]])
        expected = list(model.feature_names_in_)
        frame = frame[expected]
        probability = float(model.predict_proba(frame)[0, 1])
        label = "Fraud" if probability >= 0.5 else "Legitimate"
        amount = float(data.get("amount", frame["Amount"].iloc[0]))
    except (KeyError, TypeError, ValueError, IndexError) as exc:
        return jsonify(error=f"Invalid transaction features: {exc}"), 400
    tx = Transaction(amount=amount, risk_score=round(probability * 100, 2),
                     prediction=label, source="manual", user_id=int(get_jwt_identity()))
    db.session.add(tx)
    db.session.commit()
    return jsonify(prediction=label, risk_score=tx.risk_score, transaction=tx.public())

@predictions_bp.get("/model/status")
def model_status():
    try:
        get_model()
        return jsonify(ready=True, message="Trained model loaded.")
    except FileNotFoundError:
        return jsonify(ready=False, message=MODEL_ERROR), 503
