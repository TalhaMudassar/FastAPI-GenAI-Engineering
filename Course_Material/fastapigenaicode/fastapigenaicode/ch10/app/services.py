from core.config import settings
from openai import OpenAI

client = OpenAI(api_key=settings.openai_key)

# Sync Stream
def stream_response(prompt: str):
  with client.responses.stream(
    model="gpt-4.1-mini",
    input=prompt
  ) as stream:
    for event in stream:
      if event.type == "response.output_text.delta":
        yield event.delta

# Async Stream
async def stream_response_async(prompt: str):
  async with client.responses.stream(
    model="gpt-4.1-mini",
    input=prompt
  ) as stream:
    async for event in stream:
      if event.type == "response.output_text.delta":
        yield event.delta
