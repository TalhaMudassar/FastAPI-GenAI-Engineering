from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from services import stream_response

router = APIRouter()

@router.get("/stream")
async def get_stream():
  return StreamingResponse(
    stream_response("Explain FastAPI"),
    media_type="text/plain"
  )
