# Async OpenAI

from core.config import settings
from openai import AsyncOpenAI

client = AsyncOpenAI(api_key=settings.openai_key)

async def generate_text(prompt: str):

    response = await client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text