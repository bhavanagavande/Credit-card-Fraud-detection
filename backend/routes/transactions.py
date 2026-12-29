from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Transaction

transactions_bp = Blueprint("transactions", __name__)

@transactions_bp.get("")
@jwt_required()
def list_transactions():
    page = max(1, request.args.get("page", 1, type=int))
    limit = min(100, max(1, request.args.get("limit", 20, type=int)))
    query = Transaction.query.filter_by(user_id=int(get_jwt_identity()))
    status = request.args.get("status")
    if status in ("Fraud", "Legitimate"):
        query = query.filter_by(prediction=status)
    pagination = query.order_by(Transaction.created_at.desc()).paginate(page=page, per_page=limit, error_out=False)
    return jsonify(items=[x.public() for x in pagination.items],
                   total=pagination.total, page=page, pages=pagination.pages)
