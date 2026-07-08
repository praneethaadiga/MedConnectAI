from datetime import datetime
from models.db import db

class Appointment(db.Model):

    __tablename__ = "appointments"

    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(
        db.Integer,
        db.ForeignKey("patients.id"),
        nullable=False
    )

    doctor_id = db.Column(
        db.Integer,
        db.ForeignKey("doctors.id"),
        nullable=False
    )

    appointment_date = db.Column(db.Date, nullable=False)

    appointment_time = db.Column(db.Time, nullable=False)

    symptoms = db.Column(db.Text)

    status = db.Column(
        db.String(30),
        default="Pending"
    )

    queue_number = db.Column(db.Integer)

    estimated_wait = db.Column(db.Integer)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )