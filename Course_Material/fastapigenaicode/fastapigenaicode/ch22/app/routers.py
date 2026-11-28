from fastapi import APIRouter
from schemas import TaskRequest
from services import run_plan

router = APIRouter()

@router.post("/plan-agent")
async def create_task_plan(payload: TaskRequest):
  result = await run_plan(payload.goal)
  return result
