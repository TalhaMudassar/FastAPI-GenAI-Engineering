from app.core.openai_client import client

async def generate_response(user_message: str) -> str:
  try:
    response = await client.responses.create(
      model="gpt-4.1-mini",
      input=user_message
    )
    return response.output_text

  except Exception as exc:
    raise