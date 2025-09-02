# app/model/service_request.py

from app.extensions import db
from datetime import datetime

class ServiceRequest(db.Model):
    __tablename__ = "service_requests"

    service_request_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    # Plain integer fields (no ForeignKey constraints)
    user_id = db.Column(db.Integer, nullable=False)
    service_id = db.Column(db.Integer, nullable=False)

    # Other fields
    price = db.Column(db.Float, nullable=True)
    additional_details = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<ServiceRequest id={self.service_request_id} user={self.user_id} service={self.service_id}>"

    def to_dict(self):
        return {
            "service_request_id": self.service_request_id,
            "user_id": self.user_id,
            "service_id": self.service_id,
            "price": self.price,
            "additional_details": self.additional_details,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
