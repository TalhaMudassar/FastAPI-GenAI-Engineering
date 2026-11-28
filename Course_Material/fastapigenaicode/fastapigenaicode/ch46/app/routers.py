from fastapi import APIRouter
from app.schemas import ChatRequest
from app.services import (
    stateless_reply,
    stateful_reply,
    get_history,
    clear_history
)

router = APIRouter()

@router.post("/stateless/chat")
async def stateless_chat(request: ChatRequest):
    return await stateless_reply(request.message)


@router.post("/stateful/chat/{user_id}")
async def stateful_chat(user_id: str, request: ChatRequest):
    return await stateful_reply(user_id, request.message)


@router.get("/stateful/chat/{user_id}")
async def history(user_id: str):
    return await get_history(user_id)


@router.delete("/stateful/chat/{user_id}")
async def delete_history(user_id: str):
    await clear_history(user_id)
    return {
        "message": "History Cleared"
    }