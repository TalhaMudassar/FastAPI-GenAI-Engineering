from fastapi import APIRouter
from app.schemas import PromptRequest, WeatherResponse
from app.services import ask_question

router = APIRouter()


@router.post("/fun-call", response_model=WeatherResponse)
async def ask(payload: PromptRequest):
    final_text = await ask_question(payload.prompt)
    return WeatherResponse(answer=final_text)