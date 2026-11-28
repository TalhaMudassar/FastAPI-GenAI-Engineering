from core.config import settings

async def get_openai_key():
    return {"key": settings.openai_key}