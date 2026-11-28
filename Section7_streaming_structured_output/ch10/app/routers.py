from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from schemas import Prompting
from services import stream_response, stream_response_async

router = APIRouter()


# 1. Async Streaming Route (Recommended for FastAPI)
@router.post("/stream-async")
async def get_stream_async(payload: Prompting):
    return StreamingResponse(
        stream_response_async(payload.prompt),
        media_type="text/plain",
    )


# 2. Sync Streaming Route

@router.post("/stream-sync")
def get_stream_sync(payload: Prompting):
    return StreamingResponse(
        stream_response(payload.prompt),
        media_type="text/plain",
    )