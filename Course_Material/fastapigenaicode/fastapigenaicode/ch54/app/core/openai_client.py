from app.core.config import settings
from openai import AsyncOpenAI

client = AsyncOpenAI(api_key=settings.openai_key)