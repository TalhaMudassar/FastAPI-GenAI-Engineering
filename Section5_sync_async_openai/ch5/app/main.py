from fastapi import FastAPI
from routers import router as openai_router

app = FastAPI(title="Sync vs Async OpenAI API")

app.include_router(openai_router, prefix="/api/openai", tags=["OPENAI"])