import json

from core.config import settings
from openai import AsyncOpenAI
from tools import get_weather, calculate
client = AsyncOpenAI(api_key=settings.openai_key)

AVAILABLE_TOOLS ={
    "get_weather": get_weather,
    "calculate": calculate
}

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
    tools=TOOLS,
    # tool_choice="auto"  # Auto Selection
    # tool_choice="required"  # Force a tool call
    tool_choice= {
      "type": "function",
      "name": "get_weather"
    }
  )
  tool_call = response.output[0]
  print(response.output[0])

  if tool_call.type == "message":
    return response.output_text
  
  if tool_call.type == "function_call":
    tool_name = tool_call.name
    arguments = json.loads(tool_call.arguments)
    function_to_call = AVAILABLE_TOOLS[tool_name]
    tool_result = function_to_call(**arguments)
    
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
