from core.config import settings
from openai import AsyncOpenAI

client = AsyncOpenAI(api_key=settings.openai_key)

# Async Stream
async def generate_stream(prompt: str):
  async with client.responses.stream(
    model="gpt-4.1-mini",
    input=[
      {
        "role": "developer",
        "content": """
You are a helpful programming instructor.
Explain concepts in simple language.
"""
      },
      {
        "role": "user",
        "content": prompt
      }
    ]
  ) as stream:
    async for event in stream:
      if event.type == "response.output_text.delta":
        yield event.delta
    # final_response = await stream.get_final_response()
    # print(final_response)
    # print(final_response.usage)
