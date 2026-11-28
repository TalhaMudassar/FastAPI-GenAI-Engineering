from fastapi import APIRouter
from schemas import SupportRequest
from services import process_query

router = APIRouter()

@router.post("/support")
async def support(payload: SupportRequest):
  result = await process_query(payload.query)
  return result
