from flask_login import UserMixin
from models.db import db
from models.user import User

class Patient(db.Model):

    __tablename__="patients"

    id=db.Column(db.Integer,primary_key=True)

    user_id=db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    user=db.relationship(
        "User",
        backref="patient",
        uselist=False
    )

    appointments = db.relationship(
        "Appointment",
        backref="patient",
        lazy=True
    )

    name=db.Column(db.String(100))
    age=db.Column(db.Integer)
    gender=db.Column(db.String(20))
    phone=db.Column(db.String(20))
    address=db.Column(db.String(200))