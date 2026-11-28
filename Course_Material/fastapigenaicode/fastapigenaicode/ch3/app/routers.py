from fastapi import APIRouter
from schemas import RolePromptRequest
from services import generate_role_based_response
router = APIRouter()

@router.post("/role-prompt")
async def role_prompt(req: RolePromptRequest):
  return {
    "response": generate_role_based_response(
      role=req.role,
      prompt=req.prompt
    )
  }