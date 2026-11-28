from fastapi import APIRouter
from schemas import PromptRequest
from services import generate_production_response

router = APIRouter()

@router.post("/production-prompt")
async def generate_response(payload: PromptRequest):
  result = await generate_production_response(
    role= payload.role,
    task=payload.task,
    context=payload.context,
    constraints=payload.constraints,
    output_format=payload.output_format
  )
  return {
    "response": result
  }