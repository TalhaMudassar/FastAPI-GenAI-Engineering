from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from schemas import Prompting
from services import generate_stream

router = APIRouter()


@router.post("/stream-async")
async def get_stream_async(payload: Prompting):
    return StreamingResponse(
        generate_stream(payload.prompt),
        media_type="text/plain",
    )