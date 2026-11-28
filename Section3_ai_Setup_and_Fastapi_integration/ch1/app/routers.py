from fastapi import APIRouter
from services import get_openai_key

router = APIRouter()


@router.get("/")
async def get_openai():
    key = await get_openai_key()
    return key