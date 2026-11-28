from fastapi import APIRouter
from app.runner import evaluate_rag

router = APIRouter()

@router.post("/evaluate/rag")
async def evaluate_rag_endpoint():
  report = await evaluate_rag()
  return report