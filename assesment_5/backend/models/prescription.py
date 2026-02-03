from sqlalchemy import Column, Integer, String
from backend.database.connection import Base


class Prescription(Base):
    __tablename__ = "prescriptions"

    rx_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, index=True)
    visit_date = Column(String)
    medication = Column(String)
    dosage = Column(String)
    duration_days = Column(Integer)
