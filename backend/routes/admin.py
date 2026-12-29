from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Transaction

admin_bp = Blueprint("admin", __name__)

@admin_bp.get("/summary")
@jwt_required()
def summary():
    uid = int(get_jwt_identity())
    q = Transaction.query.filter_by(user_id=uid)
    total = q.count()
    fraud = q.filter_by(prediction="Fraud").count()
    return jsonify(total=total, fraud=fraud, legitimate=total-fraud,
                   fraud_rate=round((fraud/total)*100, 2) if total else 0,
                   recent=[x.public() for x in q.order_by(Transaction.created_at.desc()).limit(8)])
