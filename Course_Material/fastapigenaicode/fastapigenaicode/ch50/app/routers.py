from fastapi import APIRouter
from app.services import evaluate_prompts
router = APIRouter()

@router.post("/evaluate/prompts")
async def eval_prompts():
  return await evaluate_prompts()