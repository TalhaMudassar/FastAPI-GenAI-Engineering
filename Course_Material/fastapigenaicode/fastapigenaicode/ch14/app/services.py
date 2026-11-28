from core.config import settings
from openai import AsyncOpenAI

client = AsyncOpenAI(api_key=settings.openai_key)

TOOLS = [
  {
    "type": "function",
    "name": "get_weather",
    "description": "Get current weather information for a city.",
    "parameters":{
      "type": "object",
      "properties":{
        "city":{
          "type": "string",
          "description": "Name of the city"
        },
      },
      "required": ["city"],
      "additionalProperties": False
    }
  },
  {
    "type": "function",
    "name": "calculate",
    "description": "Perform mathematical calculations.",
    "parameters":{
      "type": "object",
      "properties":{
        "expression":{
          "type": "string",
          "description": "Mathematical expression"
        },
      },
      "required": ["expression"],
      "additionalProperties": False
    }
  },
]

async def ask_question(prompt: str):
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt,
    tools=TOOLS
  )
  return response
