from app.llm.base import LLMProvider
from anthropic import AsyncAnthropic

class AnthropicProvider(LLMProvider):
  def __init__(self, api_key: str):
    print("LLM Provider: Anthropic")
    print("Model: claude-opus-5")
    self.client = AsyncAnthropic(api_key=api_key)

  async def generate(self, prompt: str) -> str:
    response = await self.client.messages.create(
      max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="claude-opus-5",
    )
    return response.content[0].text