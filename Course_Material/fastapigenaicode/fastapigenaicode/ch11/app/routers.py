from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from services import generate_stream
from schemas import PromptRequest

router = APIRouter()

@router.post("/stream")
async def get_stream(payload: PromptRequest):
  return StreamingResponse(
    generate_stream(payload.prompt),
    media_type="text/plain"
  )
