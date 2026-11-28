from core.config import settings
from openai import AsyncOpenAI
from tools import get_weather
import json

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
  }
]

async def ask_question(prompt: str):
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt,
    tools=TOOLS
  )

  tool_call = response.output[0]
  arguments = json.loads(tool_call.arguments)
  # print(tool_call)
  # print(arguments)
  tool_result = get_weather(city=arguments['city'])

  final_response = await client.responses.create(
    model="gpt-4.1-mini",
    previous_response_id=response.id,
    input=[
      {
        "type": "function_call_output",
        "call_id": tool_call.call_id,
        "output": json.dumps(tool_result)
      }
    ]
  )
  return final_response.output_text
