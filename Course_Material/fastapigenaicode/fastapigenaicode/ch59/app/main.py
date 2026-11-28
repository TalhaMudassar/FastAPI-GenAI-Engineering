from fastapi import FastAPI
from app.routers import router as llm_router

app = FastAPI()

app.include_router(llm_router, prefix="/api/llm", tags=["LLM"])