from fastapi import APIRouter
from app.schemas import PromptRequest, PromptResponse
from app.services import ask_question

router = APIRouter()


@router.post("/fun-call", response_model=PromptResponse)
async def ask(payload: PromptRequest):
    # Route handler that receives user prompt and returns final processed result
    result = await ask_question(payload.prompt)
    return PromptResponse(response=result)