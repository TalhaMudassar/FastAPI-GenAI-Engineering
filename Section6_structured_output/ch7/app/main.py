from fastapi import FastAPI
from routers import router as candidate_router

app = FastAPI(title="Structured Outputs API")

app.include_router(candidate_router, prefix="/api/openai", tags=["OPENAI"])