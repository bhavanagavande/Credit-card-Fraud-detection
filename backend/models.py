from datetime import datetime, timezone
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(180), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="analyst")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def public(self):
        return {"id": self.id, "name": self.name, "email": self.email, "role": self.role}

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    risk_score = db.Column(db.Float, nullable=False)
    prediction = db.Column(db.String(20), nullable=False)
    source = db.Column(db.String(30), default="manual")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)

    def public(self):
        return {
            "id": self.id, "amount": self.amount, "risk_score": self.risk_score,
            "prediction": self.prediction, "source": self.source,
            "created_at": self.created_at.isoformat()
        }
