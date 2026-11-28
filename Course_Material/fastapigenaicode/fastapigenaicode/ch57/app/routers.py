from fastapi import APIRouter
from app.agent import run_agent
from app.schemas import ChatRequest, ChatResponse
from app.services import get_apr, apr, apr_reject
router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
  return await run_agent(user_input=request.message)

@router.get("/approvals/{approval_id}")
async def get_approval_endpoint(approval_id: str):
  return await get_apr(approval_id)

@router.post("/approvals/{approval_id}/approve")
async def approval_endpoint(approval_id: str):
  return await apr(approval_id)

@router.post("/approvals/{approval_id}/reject")
async def reject_approval_endpoint(approval_id: str):
  return await apr_reject(approval_id)

