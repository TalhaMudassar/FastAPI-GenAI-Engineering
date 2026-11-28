from fastapi import FastAPI
from routers import router as classification_router

app = FastAPI(title="Enum Structured Output Classification API")

app.include_router(classification_router, prefix="/api/openai", tags=["OPENAI"])