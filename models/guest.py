from models import db
from datetime import datetime

class Guest(db.Model):
    __tablename__ = 'guests'
    
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True)
    phone = db.Column(db.String(20))
    nationality = db.Column(db.String(50))
    document_type = db.Column(db.String(50))  # passport, id_card, etc.
    document_number = db.Column(db.String(50))
    address = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    reservations = db.relationship('Reservation', backref='guest', lazy=True)
    
    def __repr__(self):
        return f'<Guest {self.first_name} {self.last_name}>'
