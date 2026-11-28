from app.core.openai_client import client
from app.schemas import ChatResponse

async def generate_response(prompt: str) -> ChatResponse:
  try:
    response = await client.responses.parse(
      model="gpt-4.1-mini",
      input=[
            {
                "role": "developer",
                "content": """
You are a helpful product recommendation assistant.

Return useful product recommendations
based on the user's request.
""",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        text_format=ChatResponse,
    )
    return response.output_parsed

  except Exception as exc:
    raise