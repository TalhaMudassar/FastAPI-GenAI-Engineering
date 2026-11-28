from fastapi import APIRouter
from app.schemas import ChatRequest
from app.services import generate_response
from fastapi.responses import StreamingResponse

router = APIRouter()

@router.post("/chat")
async def chat_endpoint(request: ChatRequest):
  return StreamingResponse(
    generate_response(request.prompt),
    media_type="text/plain"
  )