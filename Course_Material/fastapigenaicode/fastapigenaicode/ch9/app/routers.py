from fastapi import APIRouter
from services import extract_information
from schemas import PromptRequest

router = APIRouter()

@router.post("/ticket-data")
async def extract_info(payload: PromptRequest):
  result = extract_information(payload.prompt)
  return result.model_dump()