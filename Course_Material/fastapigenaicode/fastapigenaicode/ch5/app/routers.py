from fastapi import APIRouter
from schemas import PromptRequest
from services import generate_text

router = APIRouter()

@router.post("/generate")
async def generate(req:PromptRequest):
  return generate_text(req.prompt)