from fastapi import APIRouter
from schemas import PromptRequest, PromptResponse
from services import generate_text_sync, generate_text_async

router = APIRouter()


# -------------------------------------------------------------
# 1. Sync Route
# NOTE: Use regular 'def' (NOT 'async def') so FastAPI executes
# this inside an external thread pool instead of blocking the loop.
# -------------------------------------------------------------
@router.post("/generate-sync", response_model=PromptResponse)
def generate_sync_endpoint(req: PromptRequest):
    result = generate_text_sync(req.prompt)
    return PromptResponse(response=result, mode="synchronous")


# -------------------------------------------------------------
# 2. Async Route
# Uses 'async def' and 'await' to achieve high-concurrency I/O.
# -------------------------------------------------------------
@router.post("/generate-async", response_model=PromptResponse)
async def generate_async_endpoint(req: PromptRequest):
    result = await generate_text_async(req.prompt)
    return PromptResponse(response=result, mode="asynchronous")