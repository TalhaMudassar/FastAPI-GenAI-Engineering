from fastapi import APIRouter
from schemas import RolePromptRequest, RolePromptResponse
from services import generate_role_based_response

router = APIRouter()


@router.post("/role-based-prompt", response_model=RolePromptResponse)
async def rolebase_generation(req: RolePromptRequest):
    result = await generate_role_based_response(
        role=req.role,
        prompt=req.prompt,
    )
    return RolePromptResponse(
        role=req.role,
        response=result,
    )