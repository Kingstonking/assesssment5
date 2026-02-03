import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv(".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("❌ GROQ_API_KEY not found in .env (project root)")

client = Groq(api_key=api_key)


def call_llm(prompt: str, max_tokens: int = 250):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content.strip()
