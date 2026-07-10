from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import (
    login_required,
    current_user
)

from datetime import datetime

from models import appointment
from models.db import db
from models.doctor import Doctor
from models.patient import Patient
from models.appointment import Appointment

appointment_bp = Blueprint(
    "appointment_bp",
    __name__
)


# ======================================
# BOOK APPOINTMENT
# ======================================

@appointment_bp.route(
    "/appointment/book/<int:doctor_id>",
    methods=["GET", "POST"]
)
@login_required
def book_page(doctor_id):

    doctor = Doctor.query.get_or_404(doctor_id)

    patient = Patient.query.filter_by(
        user_id=current_user.id
    ).first()

    if request.method == "POST":

        appointment_date = request.form["appointment_date"]
        appointment_time = request.form["appointment_time"]
        symptoms = request.form["symptoms"]

        appointment_date = datetime.strptime(
            appointment_date,
            "%Y-%m-%d"
        ).date()

        appointment_time = datetime.strptime(
            appointment_time,
            "%H:%M"
        ).time()

        # Queue calculation
        queue = Appointment.query.filter_by(
            doctor_id=doctor.id,
            appointment_date=appointment_date
        ).count()

        queue_number = queue + 1

        estimated_wait = queue * doctor.slot_duration

        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            symptoms=symptoms,
            queue_number=queue_number,
            estimated_wait=estimated_wait,
            status="Pending"
        )

        db.session.add(appointment)
        db.session.commit()

        flash(
            "Appointment Booked Successfully!",
            "success"
        )

        return redirect(
            url_for("appointment_bp.my_appointments")
        )

    return render_template(
        "book_appointment.html",
        doctor=doctor
    )


# ======================================
# MY APPOINTMENTS
# ======================================

@appointment_bp.route("/patient/my-appointments")
@login_required
def my_appointments():

    patient = Patient.query.filter_by(
        user_id=current_user.id
    ).first()

    if not patient:
        flash("Patient profile not found.", "danger")
        return redirect(url_for("auth.logout"))
    appointments = Appointment.query.filter_by(
        patient_id=patient.id
    ).order_by(
        Appointment.appointment_date.desc()
    ).all()

    return render_template(
        "my_appointments.html",
        appointments=appointments
    )


@appointment_bp.route("/appointment/cancel/<int:id>")
@login_required
def cancel_appointment(id):

    appointment = Appointment.query.get_or_404(id)

    patient = Patient.query.filter_by(
        user_id=current_user.id
    ).first()

    if appointment.patient_id != patient.id:
        flash("Unauthorized", "danger")
        return redirect(url_for("appointment_bp.my_appointments"))

    if appointment.status == "Pending":
        appointment.status = "Cancelled"
        db.session.commit()
        flash("Appointment Cancelled Successfully", "success")
    else:
        flash("Only pending appointments can be cancelled.", "warning")

    return redirect(url_for("appointment_bp.my_appointments"))