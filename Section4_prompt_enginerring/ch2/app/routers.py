from fastapi import APIRouter
from schemas import PromptRequest, PromptResponse
from services import generate_zero_shot, generate_few_shot

router = APIRouter()


@router.post("/zero-shot", response_model=PromptResponse)
async def get_openai_zero_shot(req: PromptRequest):
    result = await generate_zero_shot(req.prompt)
    return PromptResponse(response=result)


@router.post("/few-shot", response_model=PromptResponse)
async def get_openai_few_shot(req: PromptRequest):
    result = await generate_few_shot(req.prompt)
    return PromptResponse(response=result)