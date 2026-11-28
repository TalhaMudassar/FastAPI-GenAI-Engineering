from fastapi import APIRouter
from schemas import SearchRequest
from services import search

router = APIRouter()

@router.post("/search")
async def similarity_search(request: SearchRequest):
  result = await search(request.question)
  return result
