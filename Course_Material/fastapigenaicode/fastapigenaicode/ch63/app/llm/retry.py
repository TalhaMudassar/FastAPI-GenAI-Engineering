import asyncio
from collections.abc import Awaitable, Callable

class RetryPolicy:

  def __init__(self, max_retries: int, delay: float):
    self.max_retries = max_retries
    self.delay = delay

  async def execute(self, operation: Callable[[], Awaitable[str]]):
    total_attempts = self.max_retries + 1
    for attempt in range(1, total_attempts + 1):
      try:
        print(f"LLM attempt {attempt}/{total_attempts}")
        return await operation()
      except Exception as error:
        print(f"LLm attempt {attempt} failed")
        if attempt == total_attempts:
          raise

        if self.delay > 0:
          await asyncio.sleep(self.delay)

    raise RuntimeError("Retry execution failed unexpectedly.")