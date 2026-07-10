from flask import Blueprint, render_template, request
from flask_login import login_required

from models.doctor import Doctor
from utils.distance import calculate_distance

doctor_bp = Blueprint("doctor_routes", __name__)


@doctor_bp.route("/patient/doctors")
@login_required
def nearby_doctors():

    search = request.args.get("search", "")
    specialization = request.args.get("specialization", "")

    query = Doctor.query

    # Search by doctor name
    if search:
        query = query.filter(
            Doctor.name.ilike(f"%{search}%")
        )

    # Filter by specialization
    if specialization:
        query = query.filter(
            Doctor.specialization == specialization
        )

    # Get doctors ordered by rating
    doctors = query.order_by(
        Doctor.rating.desc()
    ).all()

    # ----------------------------------------------------
    # Temporary Patient Location (Bangalore)
    # Later this will come from GPS
    # ----------------------------------------------------

    patient_lat = 12.9716
    patient_lon = 77.5946

    # Calculate distance for every doctor
    for doctor in doctors:

        doctor.distance = calculate_distance(
            patient_lat,
            patient_lon,
            doctor.latitude,
            doctor.longitude
        )

    # Sort doctors by nearest distance
    doctors = sorted(
        doctors,
        key=lambda d: d.distance
    )

    # Dropdown list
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