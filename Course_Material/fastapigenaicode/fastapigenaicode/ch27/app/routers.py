from fastapi import APIRouter
from schemas import BlogRequest
from services import generate_blog

router = APIRouter()

@router.post("/blog")
async def create_blog(payload: BlogRequest):
  result = await generate_blog(payload.topic)
  return result
