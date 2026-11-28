from app.core.config import settings
from app.llm.base import LLMProvider
from app.llm.openai import OpenAIProvider
from app.llm.demo import DemoProvider
from app.llm.anthropic import AnthropicProvider

class ProviderRouter:
  def get_llm_provider(self, provider: str) -> LLMProvider:
    provider = provider.lower()

    if provider == "openai":
        return OpenAIProvider(api_key=settings.openai_key)
    
    if provider == "anthropic":
      return AnthropicProvider(api_key=settings.anthropic_key)
  
    if provider == "demo":
      return DemoProvider()
  
    raise ValueError(f"Unsupported LLM provider: {provider}")