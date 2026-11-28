from fastapi import APIRouter
from app.runner import evaluate_agent

router = APIRouter()

@router.post("/evaluate/agent")
async def evaluate_agent_endpoint():
  report = await evaluate_agent()
  return report