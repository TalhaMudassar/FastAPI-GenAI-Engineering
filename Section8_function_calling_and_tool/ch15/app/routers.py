from fastapi import APIRouter
from app.schemas import PromptRequest, PromptResponse
from app.services import ask_question

router = APIRouter()


@router.post("/multi-tool-call", response_model=PromptResponse)
async def ask(payload: PromptRequest):
    result = await ask_question(payload.prompt)
    return PromptResponse(response=result)