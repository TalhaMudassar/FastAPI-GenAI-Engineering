from fastapi import APIRouter
from schemas import QuestionRequest
from services import ask

router = APIRouter()

@router.post("/chat")
async def chat(request: QuestionRequest):
  result = await ask(request.question)
  return result
