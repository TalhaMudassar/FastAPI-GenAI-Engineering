from fastapi import APIRouter
from schemas import EmbeddingRequest
from services import create_embedding

router = APIRouter()

@router.post("/embedding")
async def generate_embedding(request: EmbeddingRequest):
  result = await create_embedding(request.text)
  return result
