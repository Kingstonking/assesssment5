from fastapi import FastAPI

from backend.routes.ask_route import router as ask_router
from backend.routes.patient_route import router as patient_router

app = FastAPI(title="Healthcare Clinical Assistant (Non-Diagnostic)")

app.include_router(ask_router)
app.include_router(patient_router)
