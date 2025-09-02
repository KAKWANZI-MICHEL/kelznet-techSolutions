from app.extensions import db
from datetime import datetime

class About(db.Model):
    __tablename__ = "about"

    id = db.Column(db.Integer, primary_key=True)

    # Intro
    intro_text = db.Column(db.Text, nullable=True)
    intro_image = db.Column(db.String(255), nullable=True)

    # Vision
    vision_title = db.Column(db.String(150), nullable=True)
    vision_text = db.Column(db.Text, nullable=True)

    # Mission
    mission_title = db.Column(db.String(150), nullable=True)
    mission_text = db.Column(db.Text, nullable=True)

    # Values
    values_title = db.Column(db.String(150), nullable=True)
    values_list = db.Column(db.Text, nullable=True)  # stored as newline-separated string

   
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<About id={self.id} intro={self.intro_text[:30] if self.intro_text else ''}>"
