from fastapi import APIRouter
from schemas import WorkflowRequest
from services import generate_blog

router = APIRouter()

@router.post("/generate-blog")
async def create_task_plan(payload: WorkflowRequest):
  blog = await generate_blog(payload.topic)
  return {
    "blog": blog
  }
