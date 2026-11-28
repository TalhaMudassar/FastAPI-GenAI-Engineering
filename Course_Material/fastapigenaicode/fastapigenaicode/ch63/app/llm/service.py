from app.llm.provider_router import ProviderRouter
from app.llm.model_router import ModelRouter
from app.llm.fallback import FallbackPolicy
from app.llm.retry import RetryPolicy
from app.core.config import settings

class LLMService:
  def __init__(self, primary_provider: str, fallback_provider: str):
    self.primary_provider = primary_provider
    self.fallback_provider = fallback_provider

    self.provider_router = ProviderRouter()
    self.model_router = ModelRouter()

    self.fallback_policy = FallbackPolicy()

    self.retry_policy = RetryPolicy(
      max_retries=settings.llm_max_retries,
      delay=settings.llm_retry_delay,
    )

  async def generate(self, prompt: str) -> str:
    try:
      # Get Primary Provider
      provider = self.provider_router.get_llm_provider(self.primary_provider)

      # Select Model for Primary Provider
      model = self.model_router.select_model(prompt=prompt, provider=self.primary_provider)

      print(f"Primary Provider: {self.primary_provider}")
      print(f"Primary Model: {model}")

      # Call Primary Provider
      async def primary_operation():
        return await provider.generate(prompt=prompt, model=model)
      return await self.retry_policy.execute(operation=primary_operation)
    
    except Exception as error:
      print(f"Primary Provider Failed: {error}")

      # Ask fallback policy whether this error should trigger fallback
      should_fallback = self.fallback_policy.should_fallback(error)

      #  DO not fallback
      if not should_fallback:
        raise

      # Fallback Request
      print(f"Switching to fallback provider: {self.fallback_provider}")

      # Get fallback Provider
      provider = self.provider_router.get_llm_provider(self.fallback_provider)

      # Select Model for fallback Provider
      model = self.model_router.select_model(prompt=prompt, provider=self.fallback_provider)

      print(f"Fallback model: {model}")

      # Call fallback Provider
      return await provider.generate(prompt=prompt, model=model)

            