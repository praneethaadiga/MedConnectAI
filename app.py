from flask import Flask, render_template
from flask_login import login_required

from config import Config
from models.db import db, login_manager
from flask_migrate import Migrate
from routes.doctor_dashboard import doctor
from models.user import User
from models.patient import Patient
from models.doctor import Doctor
from models.appointment import Appointment
from routes.doctor_routes import doctor_bp
from routes.auth import auth   # <-- ADD THIS
from routes.appointment_routes import appointment_bp
from routes.doctor_dashboard import doctor
from routes.chatbot import chatbot
from routes.patient_dashboard import patient
app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)

migrate = Migrate(app, db)

app.register_blueprint(auth)   # <-- ADD THIS
app.register_blueprint(doctor)
app.register_blueprint(doctor_bp)
app.register_blueprint(appointment_bp)
app.register_blueprint(chatbot)
app.register_blueprint(patient)
# app.register_blueprint(doctor)
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/")
def home():
    return render_template("landing.html")


# @doctor_bp.route("/patient/doctors")
# @login_required
# def nearby_doctors():

#     doctors = Doctor.query.all()

#     return render_template(
#         "doctors.html",
#         doctors=doctors
#     )

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)