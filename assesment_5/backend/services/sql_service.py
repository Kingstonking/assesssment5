from sqlalchemy.orm import Session
from sqlalchemy import text
import re
from backend.services.llm_service import call_llm


def clean_sql(sql: str) -> str:
    sql = re.sub(r"```sql", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"```", "", sql)
    return sql.strip()


def question_to_sql(question: str) -> str:
    prompt = f"""
You are a SQLite expert.

Tables:

1) patients
Columns:
- patient_pk
- patient_id
- name

2) visits
Columns:
- visit_id
- patient_id
- visit_date
- notes

3) prescriptions
Columns:
- rx_id
- patient_id
- visit_date
- medication
- dosage
- duration_days

4) insurance_plans
Columns:
- plan_id
- provider
- plan_name
- coverage_rules

Write a SQL query to answer this question:
{question}

Rules:
- Use ONLY these tables and columns
- Use JOIN only if needed (patients.patient_id can match visits.patient_id / prescriptions.patient_id)
- Output ONLY SQL (no explanation)
"""
    return call_llm(prompt, max_tokens=140)


def run_sql(db: Session, sql_query: str):
    result = db.execute(text(sql_query))
    return result.fetchall()


def get_sql_context(db: Session, question: str):
    sql_query = question_to_sql(question)
    sql_query = clean_sql(sql_query)

    try:
        rows = run_sql(db, sql_query)
        return sql_query, str(rows)
    except Exception as e:
        return sql_query, f"SQL ERROR: {str(e)}"
