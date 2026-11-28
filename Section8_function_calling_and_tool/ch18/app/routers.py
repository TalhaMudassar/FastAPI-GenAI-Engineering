from fastapi import APIRouter
from services import ask_question
from schemas import PromptRequest

router = APIRouter()

@router.post("/multi-tool-call")
async def ask(payload: PromptRequest):
  result = await ask_question(payload.prompt)
  return {
    "response": result
  }
