from backend.database.connection import Base, engine, SessionLocal
from backend.models.patient import Patient
from backend.models.visit import Visit
from backend.models.prescription import Prescription
from backend.models.insurance import InsurancePlan


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
    
        for model in (Prescription, Visit, Patient, InsurancePlan):
            db.query(model).delete()

    
        db.add_all([
            Patient(patient_id="P101", name="Suresh Kumar"),
            Patient(patient_id="P102", name="Priya Nair"),
            Patient(patient_id="P103", name="Arjun Mehta"),
        ])

        db.add_all([
            Visit(
                patient_id="P101",
                visit_date="2026-02-05",
                notes="Patient complained of sore throat and mild fever."
            ),
            Visit(
                patient_id="P102",
                visit_date="2026-02-10",
                notes="Patient experienced stomach pain after meals."
            ),
            Visit(
                patient_id="P103",
                visit_date="2026-02-12",
                notes="Annual health check-up. Blood pressure slightly high."
            ),
        ])

        db.add_all([
            Prescription(
                patient_id="P101",
                visit_date="2026-02-05",
                medication="Azithromycin",
                dosage="500mg",
                duration_days=3
            ),
            Prescription(
                patient_id="P102",
                visit_date="2026-02-10",
                medication="Omeprazole",
                dosage="20mg",
                duration_days=7
            ),
            Prescription(
                patient_id="P103",
                visit_date="2026-02-12",
                medication="Amlodipine",
                dosage="5mg",
                duration_days=30
            ),
        ])

        # Insurance Plans (changed data)
        db.add_all([
            InsurancePlan(
                provider="CareSecure",
                plan_name="Basic Care",
                coverage_rules=(
                    "Covers OPD consultations only. "
                    "No diagnostic coverage. Max OPD claim 3000 per year."
                )
            ),
            InsurancePlan(
                provider="LifeShield",
                plan_name="Premium Care",
                coverage_rules=(
                    "Covers OPD, diagnostics, and medicines. "
                    "Pre-approval required for surgeries."
                )
            ),
        ])

        db.commit()
        print("✅ Database seeded successfully with new sample data")

    finally:
        db.close()
if __name__ == "__main__":
    seed()
