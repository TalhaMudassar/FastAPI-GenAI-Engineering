from app.core.openai_client import client
from app.core.logging_config import logger

async def generate_response(user_message: str, request_id: str) -> str:
  logger.info(f"LLM request started | request id:{request_id}")
  try:
    response = await client.responses.create(
      model="gpt-4.1-mini",
      input=user_message
    )
    logger.info(f"LLM request completed | request id:{request_id}")
    return response.output_text

  except Exception:
    logger.exception(f"LLM request failed | request id:{request_id}")
    raise