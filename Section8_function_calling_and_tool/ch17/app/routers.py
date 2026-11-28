from fastapi import APIRouter
from app.services import ask_question
from app.schemas import PromptRequest

router = APIRouter()

@router.post("/multi-tool-call")
async def ask(payload: PromptRequest):
  result = await ask_question(payload.prompt)
  return {
    "response": result
  }
