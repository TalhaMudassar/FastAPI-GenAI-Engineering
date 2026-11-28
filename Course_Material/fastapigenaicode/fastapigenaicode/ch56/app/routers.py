from fastapi import APIRouter
from app.agent import run_agent
from app.schemas import ChatRequest, ChatResponse

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
  return await run_agent(user_input=request.message)