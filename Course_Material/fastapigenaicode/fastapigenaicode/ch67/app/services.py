from app.core.openai_client import client
from app.core.logging_config import logger
import time

async def generate_response(user_message: str, request_id: str) -> str:
  start_time = time.perf_counter()

  logger.info(f"LLM request started | request id:{request_id}")
  try:
    response = await client.responses.create(
      model="gpt-4.1-mini",
      input=user_message
    )
    end_time = time.perf_counter()
    latency_ms = (end_time - start_time) * 1000

    usage = response.usage

    input_tokens = usage.input_tokens
    output_tokens = usage.output_tokens
    total_tokens = input_tokens + output_tokens

    logger.info(
      f"LLM request completed | request id:{request_id} | latency ms: {latency_ms} | input tokens: {input_tokens} | output tokens: {output_tokens} | total tokens: {total_tokens}" 
      )
    return response.output_text

  except Exception:
    end_time = time.perf_counter()
    latency_ms = (end_time - start_time) * 1000
    logger.exception(f"LLM request failed | request id:{request_id} | latency ms: {latency_ms}")
    raise