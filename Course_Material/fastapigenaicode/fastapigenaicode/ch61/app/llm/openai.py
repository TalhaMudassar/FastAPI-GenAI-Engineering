from openai import AsyncOpenAI
from app.llm.base import LLMProvider

class OpenAIProvider(LLMProvider):
  def __init__(self, api_key: str):
    print("LLM Provider: OpenAI")
    self.client = AsyncOpenAI(api_key=api_key)

  async def generate(self, prompt: str, model: str) -> str:
    response = await self.client.responses.create(
      model=model,
      input=prompt
    )
    return response.output_text