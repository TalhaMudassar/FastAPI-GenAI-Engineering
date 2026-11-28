from fastapi import APIRouter, Response, status
from app.schemas import (
    ChatRequest,
    ChatResponse,
)
from app.services import (
    chat,
    clear_memories,
    get_memories,
    search_memories,
)

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_api(request: ChatRequest):
    return await chat(
        user_id=request.user_id,
        message=request.message,
    )

@router.get("/memories/{user_id}")
async def get_memories_api(user_id: int):
    return await get_memories(user_id=user_id)

@router.get("/memories/{user_id}/search")
async def search_memories_api(user_id: int, query: str):
    return await search_memories(
        user_id=user_id,
        query=query,
    )

@router.delete("/memories/{user_id}")
async def clear_memories_api(user_id: int):
    await clear_memories(user_id=user_id)
    return {
        "message": "All memories deleted successfully."
    }