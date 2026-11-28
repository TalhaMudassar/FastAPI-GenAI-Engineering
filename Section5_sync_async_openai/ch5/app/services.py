from openai import OpenAI, AsyncOpenAI
from core.config import settings

# 1. Synchronous client
sync_client = OpenAI(api_key=settings.openai_key)

# 2. Asynchronous client
async_client = AsyncOpenAI(api_key=settings.openai_key)


# --- SYNCHRONOUS FUNCTION ---
def generate_text_sync(prompt: str) -> str:
    """
    Blocks the thread until OpenAI finishes and returns the response.
    """
    response = sync_client.responses.create(
        model="gpt-5.4-mini",
        input=prompt,
        max_output_tokens=200,  # Guards daily free quota
    )
    return response.output_text.strip()


# --- ASYNCHRONOUS FUNCTION ---
async def generate_text_async(prompt: str) -> str:
    """
    Non-blocking. Releases the event loop while waiting for OpenAI.
    """
    response = await async_client.responses.create(
        model="gpt-5.4-mini",
        input=prompt,
        max_output_tokens=200,  # Guards daily free quota
    )
    return response.output_text.strip()