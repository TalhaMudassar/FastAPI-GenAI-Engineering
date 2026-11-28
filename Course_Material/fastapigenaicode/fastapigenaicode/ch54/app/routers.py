from fastapi import APIRouter
from app.services import chat
from app.schemas import ChatRequest, ChatResponse

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
  return await chat(user_input=request.message)