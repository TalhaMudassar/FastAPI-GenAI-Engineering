from app.llm.base import LLMProvider
from anthropic import AsyncAnthropic

class AnthropicProvider(LLMProvider):
  def __init__(self, api_key: str):
    print("LLM Provider: Anthropic")
    self.client = AsyncAnthropic(api_key=api_key)

  async def generate(self, prompt: str, model:str) -> str:
    response = await self.client.messages.create(
      max_tokens=1024,
      messages=[
          {
              "role": "user",
              "content": prompt,
          }
      ],
      model=model,
    )
    return response.content[0].text