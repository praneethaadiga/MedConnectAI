from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    request
)
from flask_login import login_required, current_user

from models.db import db
from models.doctor import Doctor
from models.appointment import Appointment

from datetime import date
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

    if not doctor_profile:
        flash("Doctor profile not found.", "danger")
        return redirect(url_for("auth.logout"))

    # appointments = Appointment.query.filter_by(
    #     doctor_id=doctor_profile.id
    # ).all()
    # today = date.today()

    appointments = Appointment.query.filter_by(
        doctor_id=doctor_profile.id,
        # appointment_date=today
        ).order_by(
        Appointment.queue_number
    ).all()

    pending = Appointment.query.filter_by(
        doctor_id=doctor_profile.id,
        # appointment_date=today,
        status="Pending"
    ).count()

    accepted = Appointment.query.filter_by(
        doctor_id=doctor_profile.id,
        # appointment_date=today,
        status="Accepted"
    ).count()

    rejected = Appointment.query.filter_by(
        doctor_id=doctor_profile.id,
        # appointment_date=today,
        status="Rejected"
    ).count()

    completed = Appointment.query.filter_by(
    doctor_id=doctor_profile.id,
    # appointment_date=today,
    status="Completed"
    ).count()

    today_count = len(appointments)

    return render_template(
        "doctor_dashboard.html",
        doctor=doctor_profile,
        appointments=appointments,
        pending=pending,
        accepted=accepted,
        rejected=rejected,
        completed=completed,
        today_count=today_count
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

@doctor.route("/doctor/profile")
@login_required
def profile():

    doctor_profile = Doctor.query.filter_by(
        user_id=current_user.id
    ).first()

    return render_template(
        "doctor_profile.html",
        doctor=doctor_profile
    )

@doctor.route("/doctor/profile/edit", methods=["GET", "POST"])
@login_required
def edit_profile():

    doctor_profile = Doctor.query.filter_by(
        user_id=current_user.id
    ).first()

    if not doctor_profile:
        flash("Doctor profile not found.", "danger")
        return redirect(url_for("auth.logout"))


    if request.method == "POST":

        doctor_profile.phone = request.form["phone"]
        doctor_profile.address = request.form["address"]
        doctor_profile.consultation_fee = request.form["consultation_fee"]
        doctor_profile.available = "available" in request.form

        db.session.commit()

        flash("Profile Updated Successfully", "success")

        return redirect(url_for("doctor.profile"))

    return render_template(
        "edit_doctor_profile.html",
        doctor=doctor_profile
    )

@doctor.route("/doctor/complete/<int:appointment_id>")
@login_required
def complete_appointment(appointment_id):

    appointment = Appointment.query.get_or_404(appointment_id)

    appointment.status = "Completed"

    db.session.commit()

    flash("Appointment Completed Successfully", "success")

    return redirect(url_for("doctor.dashboard"))

