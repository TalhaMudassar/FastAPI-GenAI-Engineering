from fastapi import APIRouter
from schemas import PromptRequest
from services import generate_text

router = APIRouter()

@router.post("/async-generate")
async def generate(req:PromptRequest):
  result = await generate_text(req.prompt)
  return result