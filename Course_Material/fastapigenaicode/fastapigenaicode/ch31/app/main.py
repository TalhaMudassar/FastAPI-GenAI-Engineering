from fastapi import FastAPI
from routers import router as openai_router
from services import load_embeddings
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await load_embeddings()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(openai_router, prefix="/api/openai", tags=["OpenAI"])
