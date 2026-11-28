from fastapi import APIRouter
from app.schemas import ChatRequest, ChatResponse
from app.services import generate_response

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
  response = await generate_response(user_message=request.message)
  return ChatResponse(response=response)