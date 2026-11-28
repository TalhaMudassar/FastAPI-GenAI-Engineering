from fastapi import APIRouter
from app.schemas import ChatRequest, ChatResponse
from app.services import generate_response

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
  return await generate_response(request.prompt)