from openai import AsyncOpenAI
from core.config import settings
from schemas import TicketClassification

client = AsyncOpenAI(api_key=settings.openai_key)


async def classify_ticket(prompt: str) -> TicketClassification:
    """
    Enum Structured Output:
    Constrains the model's output strictly to the allowed values defined in TicketCategory.
    """
    response = await client.responses.parse(
        model="gpt-5.4-mini",  # Safe within your 2.5M daily free token allowance[cite: 2]
        input=[
            {
                "role": "developer",
                "content": (
                    "You are a customer support ticket routing classifier. "
                    "Analyze the user's issue and classify it into the exact appropriate category."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        text_format=TicketClassification,
        max_output_tokens=50,  # Classification needs very few tokens; protects quota[cite: 2]
    )
    return response.output_parsed