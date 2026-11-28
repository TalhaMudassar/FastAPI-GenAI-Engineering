from fastapi import FastAPI
from routers import router as stream_router

app = FastAPI(title="Async Streaming API")

app.include_router(stream_router, prefix="/api/openai", tags=["OPENAI"])