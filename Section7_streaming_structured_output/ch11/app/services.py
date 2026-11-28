from typing import AsyncGenerator
from openai import AsyncOpenAI
from core.config import settings

client = AsyncOpenAI(api_key=settings.openai_key)


async def generate_stream(prompt: str) -> AsyncGenerator[str, None]:
    """
    Asynchronous streaming generator.
    Streams tokens in real time and inspects final response metrics
    (token usage, total duration) in the server logs.
    """
    async with client.responses.stream(
        model="gpt-4.1-mini",  # Safe within your 2.5M daily free token allowance
        input=[
            {
                "role": "developer",
                "content": (
                    "You are a helpful programming instructor. "
                    "Explain concepts in simple language."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        max_output_tokens=250,  # Guards quota against runaway completions
    ) as stream:
        async for event in stream:
            if event.type == "response.output_text.delta":
                yield event.delta

        # Retrieve and inspect the completed response object after streaming finishes
        final_response = await stream.get_final_response()
        print("\n--- STREAM COMPLETED ---")
        print(f"Model: {final_response.model}")
        if hasattr(final_response, "usage") and final_response.usage:
            print(f"Total Tokens: {final_response.usage.total_tokens}")
            print(f"Input Tokens: {final_response.usage.input_tokens}")
            print(f"Output Tokens: {final_response.usage.output_tokens}")
        print("-------------------------\n")