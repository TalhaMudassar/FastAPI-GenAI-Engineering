from openai import AsyncOpenAI
from app.core.config import settings

# Initialize OpenAI client with API key from settings
client = AsyncOpenAI(api_key=settings.openai_key)

# Define multiple tools for the model to choose from
TOOLS = [
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get current weather information for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "Name of the city",
                },
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    },
    {
        "type": "function",
        "name": "calculate",
        "description": "Perform mathematical calculations.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression, e.g. 20 * 5",
                },
            },
            "required": ["expression"],
            "additionalProperties": False,
        },
    },
]


async def ask_question(prompt: str):
    """
    Sends the prompt along with multiple available tools.
    The model autonomously decides which tool matches the user's intent.
    """
    response = await client.responses.create(
        model="gpt-4.1-mini",  # Safe within your 2.5M daily free token allowance[cite: 2]
        input=prompt,
        tools=TOOLS,
        max_output_tokens=250,  # Guards quota against unexpected long outputs
    )
    return response