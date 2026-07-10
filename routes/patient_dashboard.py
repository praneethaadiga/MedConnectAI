from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import login_required, current_user

from models.db import db
from models.patient import Patient

patient = Blueprint("patient", __name__)


@patient.route("/patient/profile")
@login_required
def profile():

    patient_profile = Patient.query.filter_by(
        user_id=current_user.id
    ).first()

    return render_template(
        "patient_profile.html",
        patient=patient_profile
    )


@patient.route("/patient/profile/edit", methods=["GET", "POST"])
@login_required
def edit_profile():

    patient_profile = Patient.query.filter_by(
        user_id=current_user.id
    ).first()

    if not patient_profile:
        flash("Patient profile not found.", "danger")
        return redirect(url_for("auth.logout"))

    if request.method == "POST":

        patient_profile.name = request.form["name"]
        patient_profile.phone = request.form["phone"]
        patient_profile.age = request.form["age"]
        patient_profile.gender = request.form["gender"]
        patient_profile.address = request.form["address"]

        db.session.commit()

        flash("Profile Updated Successfully", "success")

        return redirect(url_for("patient.profile"))

    return render_template(
        "edit_patient_profile.html",
        patient=patient_profile
    )