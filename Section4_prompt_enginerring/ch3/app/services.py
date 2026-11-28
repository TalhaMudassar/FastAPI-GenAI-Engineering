from openai import AsyncOpenAI
from core.config import settings

client = AsyncOpenAI(api_key=settings.openai_key)


async def generate_role_based_response(role: str, prompt: str) -> str:
    """
    Role-Based Prompting:
    Uses the developer/system role to instruct the model to adopt
    a persona, behavior, or domain expertise before handling the user input.
    """
    response = await client.responses.create(
        model="gpt-5.4-mini",  # Safe within your 2.5M daily free token allowance
        input=[
            {
                "role": "developer",
                "content": f"You are a helpful and concise {role}. Adhere strictly to this persona.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        max_output_tokens=300,  # Protects your daily free token quota
    )
    return response.output_text.strip()