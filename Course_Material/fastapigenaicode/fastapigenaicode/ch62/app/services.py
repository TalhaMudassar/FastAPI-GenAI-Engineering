from app.core.config import settings
from app.llm.service import LLMService

async def chat(message: str):
  llm = LLMService(
    primary_provider=settings.llm_provider,
    fallback_provider=settings.llm_fallback_provider,
  )
  response = await llm.generate(prompt=message)
  return {
    "response": response
    }