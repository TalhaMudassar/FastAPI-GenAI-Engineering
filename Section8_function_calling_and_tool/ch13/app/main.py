from fastapi import FastAPI
from app.routers import router as openai_router

app = FastAPI(title="Tool Execution API")

# Register the router under /api/openai
app.include_router(openai_router, prefix="/api/openai", tags=["OpenAI"])