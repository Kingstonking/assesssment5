from pydantic import BaseModel


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    question: str
    sql_query: str
    sql_result: str
    retrieved_context: list
    answer: str
