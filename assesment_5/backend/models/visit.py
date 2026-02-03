from sqlalchemy import Column, Integer, String, Text
from backend.database.connection import Base


class Visit(Base):
    __tablename__ = "visits"

    visit_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, index=True)
    visit_date = Column(String)
    notes = Column(Text)
