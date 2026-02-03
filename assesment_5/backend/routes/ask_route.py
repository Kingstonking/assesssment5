from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.schemas.query_schema import AskRequest, AskResponse
from backend.services.sql_service import get_sql_context
from backend.services.vector_service import retrieve_chunks
from backend.services.generator_service import generate_final_answer

router = APIRouter()


@router.post("/ask", response_model=AskResponse)
def ask_question(req: AskRequest, db: Session = Depends(get_db)):
    sql_query, sql_result = get_sql_context(db, req.question)
    chunks = retrieve_chunks(req.question, top_k=3)
    answer = generate_final_answer(req.question, sql_result, chunks)

    return {
        "question": req.question,
        "sql_query": sql_query,
        "sql_result": sql_result,
        "retrieved_context": chunks,
        "answer": answer,
    }
