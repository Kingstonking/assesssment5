from backend.services.llm_service import call_llm


def generate_final_answer(question: str, sql_result: str, doc_chunks: list):
    prompt = f"""
You are a Healthcare Clinical Assistant (NON-DIAGNOSTIC).

Rules:
- Do not diagnose
- Do not prescribe new medication
- Use only SQL result + guideline/policy context
- If missing info: say "Not available in record" or "Needs manual verification"

SQL Result:
{sql_result}

Guidelines/Policies Context:
{' '.join(doc_chunks)}

User Question:
{question}

Answer:
""".strip()

    return call_llm(prompt, max_tokens=230)
