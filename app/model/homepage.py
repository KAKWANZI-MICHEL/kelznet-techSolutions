from app.extensions import db
from datetime import datetime

from app.extensions import db
from datetime import datetime

class Homepage(db.Model):
    __tablename__ = 'homepage'
    __table_args__ = {'extend_existing': True}

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Homepage id={self.id} title={self.title}>"
