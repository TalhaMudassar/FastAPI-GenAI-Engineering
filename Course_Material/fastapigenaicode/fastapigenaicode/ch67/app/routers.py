from fastapi import APIRouter
from app.schemas import ChatRequest, ChatResponse
from app.services import generate_response
from uuid import uuid4

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
  request_id = f"req_{uuid4().hex}"
  response = await generate_response(user_message=request.message, request_id=request_id)
  return ChatResponse(response=response)