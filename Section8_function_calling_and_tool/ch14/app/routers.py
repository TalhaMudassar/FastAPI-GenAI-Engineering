from fastapi import APIRouter
from app.schemas import PromptRequest
from app.services import ask_question

router = APIRouter()


@router.post("/multi-tool-call")
async def ask(payload: PromptRequest):
    # Returns the complete raw model output response dump to inspect tool selection
    result = await ask_question(payload.prompt)
    return result.model_dump()