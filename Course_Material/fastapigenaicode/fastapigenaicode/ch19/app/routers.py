from fastapi import APIRouter
from services import ask_question
from schemas import PromptRequest

router = APIRouter()

@router.post("/tool-loop")
async def ask(payload: PromptRequest):
  result = await ask_question(payload.prompt)
  return {
    "response": result
  }
