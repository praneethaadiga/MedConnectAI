from flask import Blueprint, render_template, request, redirect, url_for, flash
import re
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from models.db import db
from models.user import User
from models.patient import Patient
from models.doctor import Doctor
auth = Blueprint("auth", __name__)


# ==========================
# PATIENT REGISTER
# ==========================

@auth.route("/patient/register", methods=["GET", "POST"])
def patient_register():

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        phone = request.form["phone"]
        address = request.form["address"]

        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # Check if passwords match
        if password != confirm_password:
            flash("Passwords do not match!", "danger")
            return redirect(url_for("auth.patient_register"))

        # ==========================
# VALIDATIONS
# ==========================

        if not all([name, age, gender, phone, address, email, password, confirm_password]):
            flash("All fields are required.", "danger")
            return redirect(url_for("auth.patient_register"))

        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(email_pattern, email):
            flash("Invalid email format.", "danger")
            return redirect(url_for("auth.patient_register"))

        if not phone.isdigit() or len(phone) != 10:
            flash("Phone number should contain exactly 10 digits.", "danger")
            return redirect(url_for("auth.patient_register"))

        if int(age) < 1 or int(age) > 120:
            flash("Please enter a valid age.", "danger")
            return redirect(url_for("auth.patient_register"))

        if len(password) < 8:
            flash("Password should be at least 8 characters.", "danger")
            return redirect(url_for("auth.patient_register"))

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for("auth.patient_register"))

        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already exists!", "danger")
            return redirect(url_for("auth.patient_register"))

        # Create User
        new_user = User(
            email=email,
            password=generate_password_hash(password),
            role="patient"
        )

        db.session.add(new_user)
        db.session.commit()

        # Create Patient Profile
        patient = Patient(
            user_id=new_user.id,
            name=name,
            age=age,
            gender=gender,
            phone=phone,
            address=address
        )

        db.session.add(patient)
        db.session.commit()

        flash("Registration Successful. Please Login.", "success")

        return redirect(url_for("auth.patient_login"))

    return render_template("patient_register.html")


# ==========================
# TEMPORARY LOGIN PAGE
# ==========================

@auth.route("/patient/login", methods=["GET", "POST"])
def patient_login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email, role="patient").first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            flash("Login Successful!", "success")

            return redirect(url_for("auth.patient_dashboard"))

        flash("Invalid Email or Password", "danger")

    return render_template("patient_login.html")

@auth.route("/patient/dashboard")
@login_required
def patient_dashboard():

    patient = Patient.query.filter_by(user_id=current_user.id).first()

    return render_template(
        "patient_dashboard.html",
        patient=patient
    )

@auth.route("/doctor/register", methods=["GET", "POST"])
def doctor_register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        hospital = request.form["hospital"]
        specialization = request.form["specialization"]
        qualification = request.form["qualification"]
        experience = request.form["experience"]
        consultation_fee = request.form["consultation_fee"]
        phone = request.form["phone"]
        address = request.form["address"]
        latitude = request.form["latitude"]
        longitude = request.form["longitude"]

        if password != confirm_password:
            flash("Passwords do not match!", "danger")
            return redirect(url_for("auth.doctor_register"))

        existing = User.query.filter_by(email=email).first()

        if existing:
            flash("Email already exists!", "danger")
            return redirect(url_for("auth.doctor_register"))

        user = User(
            email=email,
            password=generate_password_hash(password),
            role="doctor"
        )

        db.session.add(user)
        db.session.commit()

        doctor = Doctor(
            user_id=user.id,
            name=name,
            hospital=hospital,
            specialization=specialization,
            qualification=qualification,
            experience=experience,
            consultation_fee=consultation_fee,
            phone=phone,
            address=address,
            latitude=latitude,
            longitude=longitude
        )

        db.session.add(doctor)
        db.session.commit()

        flash("Doctor Registered Successfully", "success")

        return redirect(url_for("auth.doctor_login"))

    return render_template("doctor_register.html")

@auth.route("/doctor/login", methods=["GET", "POST"])
def doctor_login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(
            email=email,
            role="doctor"
        ).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            flash("Login Successful", "success")

            return redirect(url_for("doctor.dashboard"))

        flash("Invalid Email or Password", "danger")

    # return render_template("doctor_login.html")
    return redirect(url_for("doctor.dashboard"))

@auth.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged Out Successfully")

    return redirect("/")
