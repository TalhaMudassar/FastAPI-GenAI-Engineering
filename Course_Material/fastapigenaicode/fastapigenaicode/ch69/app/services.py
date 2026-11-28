import time
from app.core.openai_client import client
from app.core.logging_config import logger
from app.core.config import settings
from openai import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError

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

    input_cost = (input_tokens/1000000) * settings.llm_input_price_per_1m
    output_cost = (output_tokens/1000000) * settings.llm_output_price_per_1m
    total_cost = input_cost + output_cost

    logger.info(
      f"LLM request completed | request id:{request_id} | latency ms: {latency_ms} | input tokens: {input_tokens} | output tokens: {output_tokens} | total tokens: {total_tokens} | total cost: {total_cost}" 
      )
    
    return response.output_text

  except APITimeoutError as exc:
    end_time = time.perf_counter()
    latency_ms = (end_time - start_time) * 1000
    logger.exception(f"LLM Timeout error | request id:{request_id} | latency ms: {latency_ms} | error type: {type(exc).__name__} | error: {str(exc)}")

  except APIConnectionError as exc:
    end_time = time.perf_counter()
    latency_ms = (end_time - start_time) * 1000
    logger.exception(f"LLM connection error | request id:{request_id} | latency ms: {latency_ms} | error type: {type(exc).__name__} | error: {str(exc)}")

  except APIStatusError as exc:
    end_time = time.perf_counter()
    latency_ms = (end_time - start_time) * 1000
    logger.exception(f"LLM API error | request id:{request_id} | latency ms: {latency_ms} | error type: {type(exc).__name__} | error: {str(exc)}")

  except Exception as exc:
    end_time = time.perf_counter()
    latency_ms = (end_time - start_time) * 1000
    logger.exception(f"Unexpected LLM error | request id:{request_id} | latency ms: {latency_ms} | error type: {type(exc).__name__} | error: {str(exc)}")
    raise