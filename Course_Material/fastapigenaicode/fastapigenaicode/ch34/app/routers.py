from fastapi import APIRouter
from schemas import ChatRequest
from services import ask

router = APIRouter()

@router.post("/chat")
async def chat(request: ChatRequest):
  result = await ask(request.question, request.history)
  return result
