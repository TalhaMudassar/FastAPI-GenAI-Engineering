from app.core.openai_client import client

async def generate_response(prompt: str):
  try:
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
          "content": prompt,
        }
      ]
    ) as stream:
      async for event in stream:
        if event.type == "response.output_text.delta":
          yield event.delta

  except Exception as exc:
    raise