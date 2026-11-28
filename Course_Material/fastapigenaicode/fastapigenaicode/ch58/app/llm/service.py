from app.core.config import settings
from app.llm.base import LLMProvider
from app.llm.openai import OpenAIProvider

def get_llm_provider() -> LLMProvider:
  return OpenAIProvider(api_key=settings.openai_key)