from core.config import settings


async def get_openai_key():
    return {"message": settings.openai_env_key}