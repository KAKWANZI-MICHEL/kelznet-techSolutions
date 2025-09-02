from app.extensions import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

from datetime import datetime

class AdminLogin(db.Model):
    __tablename__ = 'admin_logins'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<AdminLogin {self.username}>"
