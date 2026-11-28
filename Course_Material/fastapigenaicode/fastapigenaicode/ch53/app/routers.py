from fastapi import APIRouter
from app.runner import evaluate_workflow

router = APIRouter()

@router.post("/evaluate/workflow")
async def evaluate_workflow_endpoint():
  report = await evaluate_workflow()
  return report