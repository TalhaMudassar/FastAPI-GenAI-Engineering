from fastapi import FastAPI
from app.routers import router as openai_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,

    # Frontend URL
    allow_origins=[
        "http://localhost:3000",
    ],

    # Allow cookies/authentication headers
    allow_credentials=True,

    # Allow all HTTP methods
    allow_methods=["*"],

    # Allow all request headers
    allow_headers=["*"],
)


app.include_router(openai_router, prefix="/api/openai", tags=["OpenAI"])
