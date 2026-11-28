from fastapi import FastAPI
from app.routers import router as openai_router

app = FastAPI(title="OpenAI Function Calling API")

app.include_router(openai_router, prefix="/api/openai", tags=["OpenAI"])