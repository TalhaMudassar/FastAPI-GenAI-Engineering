from typing import AsyncGenerator, Generator
from openai import OpenAI, AsyncOpenAI
from core.config import settings

# 1. Sync client for synchronous streaming
sync_client = OpenAI(api_key=settings.openai_key)

# 2. Async client for asynchronous streaming
async_client = AsyncOpenAI(api_key=settings.openai_key)


# --- Sync Stream ---
def stream_response(prompt: str) -> Generator[str, None, None]:
    """
    Synchronous streaming generator.
    """
    with sync_client.responses.stream(
        model="gpt-5.4-mini", 
        input=prompt,
        max_output_tokens=250, 
    ) as stream:
        for event in stream:
            if event.type == "response.output_text.delta":
                yield event.delta


# --- Async Stream ---
async def stream_response_async(prompt: str) -> AsyncGenerator[str, None]:
    """
    Asynchronous streaming generator.
    """
    async with async_client.responses.stream(
        model="gpt-5.4-mini", 
        input=prompt,
        max_output_tokens=250,  
    ) as stream:
        async for event in stream:
            if event.type == "response.output_text.delta":
                yield event.delta