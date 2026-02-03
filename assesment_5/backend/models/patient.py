from sqlalchemy import Column, Integer, String
from backend.database.connection import Base


class Patient(Base):
    __tablename__ = "patients"

    patient_pk = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, unique=True, index=True)
    name = Column(String)
