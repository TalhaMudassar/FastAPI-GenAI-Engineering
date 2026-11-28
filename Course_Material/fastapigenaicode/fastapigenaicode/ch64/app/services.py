from app.core.openai_client import client
from app.core.logging_config import logger

async def generate_response(user_message: str) -> str:
  logger.info("LLM request started")
  try:
    response = await client.responses.create(
      model="gpt-4.1-mini",
      input=user_message
    )
    logger.info("LLM request completed")
    return response.output_text

  except Exception:
    logger.exception("LLM request failed")
    raise