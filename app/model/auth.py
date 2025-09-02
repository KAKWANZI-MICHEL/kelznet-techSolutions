# backend/app/model/auth.py
from app.extensions import db
from datetime import datetime

class DashboardUser(db.Model):
    __tablename__ = 'dashboard_users'  # fixed table name

    user_id = db.Column(db.Integer, primary_key=True)

    # User details
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), default='client')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<DashboardUser id={self.user_id} email={self.email} role={self.role}>"
