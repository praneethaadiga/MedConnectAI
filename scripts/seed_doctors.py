import random
import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from faker import Faker
from werkzeug.security import generate_password_hash

from app import app
from models.db import db
from models.user import User
from models.doctor import Doctor

fake = Faker("en_IN")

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
    "Ophthalmologist",
    "General Physician",
    "Oncologist",
    "Urologist",
    "Pulmonologist",
    "Nephrologist",
    "Endocrinologist",
    "Gastroenterologist",
    "Rheumatologist",
    "Radiologist",
    "Surgeon"
]

hospitals = [
    "Apollo Hospital",
    "Manipal Hospital",
    "Fortis Hospital",
    "Narayana Health",
    "Aster CMI",
    "Rainbow Children's Hospital",
    "Sakra World Hospital",
    "Kauvery Hospital",
    "Vydehi Hospital",
    "Ramaiah Memorial Hospital"
]

areas = [
    ("Indiranagar", 12.9719, 77.6412),
    ("Koramangala", 12.9352, 77.6245),
    ("Whitefield", 12.9698, 77.7500),
    ("HSR Layout", 12.9116, 77.6474),
    ("Jayanagar", 12.9250, 77.5938),
    ("Hebbal", 13.0352, 77.5970),
    ("Electronic City", 12.8399, 77.6770),
    ("Rajajinagar", 12.9915, 77.5545),
    ("Malleshwaram", 13.0031, 77.5706),
    ("Yelahanka", 13.1007, 77.5963)
]

with app.app_context():

    print("Creating doctors...")

    for i in range(200):

        email = f"doctor{i+1}@medconnect.com"

        if User.query.filter_by(email=email).first():
            continue

        user = User(
            email=email,
            password=generate_password_hash("doctor123"),
            role="doctor"
        )

        db.session.add(user)
        db.session.commit()

        area = random.choice(areas)

        doctor = Doctor(
            user_id=user.id,
            name="Dr. " + fake.name(),
            specialization=random.choice(specializations),
            hospital=random.choice(hospitals),
            qualification="MBBS, MD",
            experience=random.randint(2, 25),
            consultation_fee=random.randint(300, 1500),
            phone=fake.phone_number(),
            address=area[0],
            latitude=area[1] + random.uniform(-0.01, 0.01),
            longitude=area[2] + random.uniform(-0.01, 0.01),
            rating=round(random.uniform(3.8, 5.0), 1),
            available=random.choice([True, True, True, False]),
            profile_image="doctor.png"
        )

        db.session.add(doctor)

    db.session.commit()

    print("200 doctors added successfully!")