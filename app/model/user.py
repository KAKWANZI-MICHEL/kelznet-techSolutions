from app.extensions import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'

    # Primary key
    userId = db.Column(db.Integer, primary_key=True)
    

    # User information
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='client', nullable=False)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    #service_requests = db.relationship('ServiceRequest', backref='user', lazy=True, cascade="all, delete-orphan")
    #reviews = db.relationship('Review', backref='user', lazy=True, cascade="all, delete-orphan")

    
    def __repr__(self):
        return f"<User id={self.userId} email={self.email} role={self.role}>"

    # Password helpers
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
