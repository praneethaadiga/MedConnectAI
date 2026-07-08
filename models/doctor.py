from models.db import db

class Doctor(db.Model):

    __tablename__ = "doctors"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    # Relationship with User
    user = db.relationship(
        "User",
        backref="doctor",
        uselist=False
    )

    appointments = db.relationship(
    "Appointment",
    backref="doctor",
    lazy=True
    )

    name = db.Column(db.String(100), nullable=False)

    hospital = db.Column(db.String(100), nullable=False)

    specialization = db.Column(db.String(100), nullable=False)

    qualification = db.Column(db.String(100))

    experience = db.Column(db.Integer)

    consultation_fee = db.Column(db.Integer)

    phone = db.Column(db.String(20))

    address = db.Column(db.String(200))

    latitude = db.Column(db.Float)

    longitude = db.Column(db.Float)

    rating = db.Column(db.Float, default=5.0)

    available = db.Column(db.Boolean, default=True)

    # Working schedule
    working_from = db.Column(db.Time)

    working_to = db.Column(db.Time)

    slot_duration = db.Column(db.Integer, default=20)

    max_patients = db.Column(db.Integer, default=20)

    # Doctor profile image
    profile_image = db.Column(
        db.String(255),
        default="doctor.png"
    )

    def get_role(self):
        return "doctor"