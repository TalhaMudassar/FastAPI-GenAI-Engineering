from fastapi import APIRouter
from app.services import chat
from app.schemas import ChatRequest

router = APIRouter()

@router.post("/chat")
async def chat_endpoint(request: ChatRequest):
  return await chat(message=request.message, task=request.task)

# # Rule Based and LLM Based Model Routing
# @router.post("/chat")
# async def chat_endpoint(request: ChatRequest):
#   return await chat(message=request.message)