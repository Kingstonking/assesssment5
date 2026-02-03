from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from backend.database.connection import get_db

router = APIRouter()


@router.get("/patients")
def get_patients(db: Session = Depends(get_db)):
    rows = db.execute(text("SELECT patient_id, name FROM patients ORDER BY patient_id")).fetchall()
    return [{"patient_id": r[0], "name": r[1]} for r in rows]
