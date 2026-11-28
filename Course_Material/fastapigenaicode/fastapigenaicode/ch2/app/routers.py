from fastapi import APIRouter
from services import generate_zero_shot, generate_few_shot
from schemas import PromptRequest
router = APIRouter()

@router.post("/zero-shot")
async def zero_shot(req: PromptRequest):
  return {
    "response": generate_zero_shot(req.prompt)
  }

@router.post("/few-shot")
async def few_shot(req: PromptRequest):
  return {
    "response": generate_few_shot(req.prompt)
  }