# app/model/footer.py

from app.extensions import db
from datetime import datetime

class Footer(db.Model):
    __tablename__ = "footers"  # Table name in database

    id = db.Column(db.Integer, primary_key=True)  # Unique ID
    link_name = db.Column(db.String(100), nullable=False)  # e.g., "Home"
    link_url = db.Column(db.String(255), nullable=False)  # e.g., "/"
    email = db.Column(db.String(120), nullable=False)  # Contact email
    phone = db.Column(db.String(20), nullable=True)  # Contact phone
    address = db.Column(db.String(255), nullable=True)  # Company address
    whatsapp = db.Column(db.String(255), nullable=True)  # WhatsApp link
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # Record created
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)  # Last update

    def to_dict(self):
        """Convert model to dictionary (for JSON responses)."""
        return {
            "id": self.id,
            "link_name": self.link_name,
            "link_url": self.link_url,
            "email": self.email,
            "phone": self.phone,
            "address": self.address,
            "whatsapp": self.whatsapp,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M:%S") if self.created_at else None,
            "updated_at": self.updated_at.strftime("%Y-%m-%d %H:%M:%S") if self.updated_at else None
        }
