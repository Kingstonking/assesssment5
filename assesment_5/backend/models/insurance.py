from sqlalchemy import Column, Integer, String, Text
from backend.database.connection import Base


class InsurancePlan(Base):
    __tablename__ = "insurance_plans"

    plan_id = Column(Integer, primary_key=True, index=True)
    provider = Column(String)
    plan_name = Column(String)
    coverage_rules = Column(Text)
