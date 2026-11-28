from openai import AsyncOpenAI
from app.llm.base import LLMProvider
from app.core.config import settings

class OpenAIProvider(LLMProvider):
  def __init__(self, api_key: str):
    print("LLM Provider: OpenAI")
    self.client = AsyncOpenAI(api_key=api_key)

  async def generate(self, prompt: str, model: str) -> str:

    # # Simulate failure for demonstration
    if settings.simulate_openai_failure:
      raise TimeoutError("Simulated OpenAI timeout")

    response = await self.client.responses.create(
      model=model,
      input=prompt
    )
    return response.output_text