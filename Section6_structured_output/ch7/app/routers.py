from fastapi import APIRouter
from schemas import PromptRequest, CandidateInfo
from services import extract_information

router = APIRouter()


@router.post("/candidate-info", response_model=CandidateInfo)
async def extract_info(payload: PromptRequest):
    result = await extract_information(payload.prompt)
    return result