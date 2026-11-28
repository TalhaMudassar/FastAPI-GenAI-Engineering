from fastapi import APIRouter
from app.schemas import (
    ChatRequest,
    ChatResponse,
)
from app.services.chat_service import chat_service

router = APIRouter()

@router.get("/")
async def home():
    """
    Health Check
    """
    return {
        "message": "Library AI Host Running"
    }

@router.post("/chat", response_model=ChatResponse)
async def chat(data: ChatRequest):
    result = await chat_service.chat(
        prompt=data.prompt,
    )
    return ChatResponse(**result)