from app.extensions import db
from datetime import datetime


class ContactMessage(db.Model):
    __tablename__ = 'contact_messages'
    __table_args__ = {'extend_existing': True}  # <-- add this

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
