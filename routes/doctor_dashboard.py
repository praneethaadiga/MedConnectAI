from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user

from models.db import db
from models.doctor import Doctor
from models.appointment import Appointment

doctor = Blueprint(
    "doctor",
    __name__
)


# ==========================
# DOCTOR DASHBOARD
# ==========================

@doctor.route("/doctor/dashboard")
@login_required
def dashboard():

    doctor_profile = Doctor.query.filter_by(
        user_id=current_user.id
    ).first()

    appointments = Appointment.query.filter_by(
        doctor_id=doctor_profile.id
    ).all()

    pending = Appointment.query.filter_by(
        doctor_id=doctor_profile.id,
        status="Pending"
    ).count()

    accepted = Appointment.query.filter_by(
        doctor_id=doctor_profile.id,
        status="Accepted"
    ).count()

    rejected = Appointment.query.filter_by(
        doctor_id=doctor_profile.id,
        status="Rejected"
    ).count()

    return render_template(
        "doctor_dashboard.html",
        doctor=doctor_profile,
        appointments=appointments,
        pending=pending,
        accepted=accepted,
        rejected=rejected
    )


# ==========================
# ACCEPT APPOINTMENT
# ==========================

@doctor.route("/doctor/accept/<int:appointment_id>")
@login_required
def accept_appointment(appointment_id):

    appointment = Appointment.query.get_or_404(appointment_id)

    appointment.status = "Accepted"

    db.session.commit()

    return redirect(url_for("doctor.dashboard"))


# ==========================
# REJECT APPOINTMENT
# ==========================

@doctor.route("/doctor/reject/<int:appointment_id>")
@login_required
def reject_appointment(appointment_id):

    appointment = Appointment.query.get_or_404(appointment_id)

    appointment.status = "Rejected"

    db.session.commit()

    return redirect(url_for("doctor.dashboard"))


# ==========================
# TOGGLE AVAILABILITY
# ==========================

@doctor.route("/doctor/toggle")
@login_required
def toggle_availability():

    doctor_profile = Doctor.query.filter_by(
        user_id=current_user.id
    ).first()

    doctor_profile.available = not doctor_profile.available

    db.session.commit()

    return redirect(url_for("doctor.dashboard"))