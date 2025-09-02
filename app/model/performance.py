# app/model/booking.py

from app.extensions import db
from datetime import datetime

class Booking(db.Model):
    __tablename__ = "bookings"

    booking_id = db.Column(db.Integer, primary_key=True)
    #service_id = db.Column(db.Integer, db.ForeignKey('services.id'), nullable=False)  # assuming a Service model
    guest_name = db.Column(db.String(150), nullable=False)
    guest_contact = db.Column(db.String(255), nullable=True)  # phone/email/message
    preferred_date = db.Column(db.Date, nullable=True)
    status = db.Column(db.String(50), default="pending")  # pending, confirmed, cancelled
    is_verified = db.Column(db.Boolean, default=False)  # verification status
    verification_code = db.Column(db.String(10), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship to Service (optional)
    service = db.relationship('Service', backref='bookings', lazy=True)

    def __repr__(self):
        return f"<Booking id={self.booking_id} guest={self.guest_name} verified={self.is_verified}>"

    def to_dict(self):
        return {
            "booking_id": self.booking_id,
            "service_id": self.service_id,
            "service_name": self.service.name if self.service else None,
            "client_name": self.guest_name,
            "client_contact": self.guest_contact,
            "preferred_date": self.preferred_date.isoformat() if self.preferred_date else None,
            "status": self.status,
            "is_verified": self.is_verified,
            "verification_code": self.verification_code,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
