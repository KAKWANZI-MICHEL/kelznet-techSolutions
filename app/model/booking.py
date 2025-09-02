from app.extensions import db
from datetime import datetime

class Booking(db.Model):
    __tablename__ = "bookings"

    booking_id = db.Column(db.Integer, primary_key=True)

    # Foreign key to Service
    service_id = db.Column(db.Integer, db.ForeignKey("services.id"), nullable=False)
    service = db.relationship("Service", backref=db.backref("bookings", lazy=True))

    # Client info
    client_name = db.Column(db.String(150), nullable=False)
    client_contact = db.Column(db.Text, nullable=False)

    # Booking details
    preferred_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(50), default="pending", nullable=False)

    # Verification
    verification_code = db.Column(db.String(10), nullable=False, unique=True)
    is_verified = db.Column(db.Boolean, default=False, nullable=False)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def to_dict(self):
        return {
            "booking_id": self.booking_id,
            "service_id": self.service_id,
            "service_name": self.service.name if self.service else None,
            "client_name": self.client_name,
            "client_contact": self.client_contact,
            "preferred_date": self.preferred_date.isoformat() if self.preferred_date else None,
            "status": self.status,
            "verification_code": self.verification_code,
            "is_verified": self.is_verified,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def __repr__(self):
        return f"<Booking id={self.booking_id} client={self.client_name} status={self.status}>"
