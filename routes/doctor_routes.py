from flask import Blueprint, render_template, request
from flask_login import login_required

from models.doctor import Doctor

doctor_bp = Blueprint("doctor_bp", __name__)

@doctor_bp.route("/patient/doctors")
@login_required
def nearby_doctors():

    search = request.args.get("search", "")

    specialization = request.args.get("specialization", "")

    query = Doctor.query

    if search:
        query = query.filter(
            Doctor.name.ilike(f"%{search}%")
        )

    if specialization:
        query = query.filter(
            Doctor.specialization == specialization
        )

    doctors = query.order_by(Doctor.rating.desc()).all()

    specializations = [
        "Cardiologist",
        "Neurologist",
        "Dermatologist",
        "Orthopedic",
        "Dentist",
        "Pediatrician",
        "Psychiatrist",
        "ENT Specialist",
        "Gynecologist",
        "General Physician"
    ]

    return render_template(
        "doctors.html",
        doctors=doctors,
        specializations=specializations
    )