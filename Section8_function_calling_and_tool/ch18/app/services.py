import json
import asyncio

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

async def execute_tool(tool_call):
  tool_name = tool_call.name
  arguments = json.loads(tool_call.arguments)
  function_to_call = AVAILABLE_TOOLS[tool_name]
  tool_result = await function_to_call(**arguments)
  return {
      "type": "function_call_output",
      "call_id": tool_call.call_id,
      "output": json.dumps(tool_result)
  }

async def ask_question(prompt: str):
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt,
    tools=TOOLS,
    tool_choice="auto"
  )
 
  if response.output[0].type == "message":
    return response.output_text
  
  tool_output= await asyncio.gather(
    *[
      execute_tool(tool_call) for tool_call in response.output if tool_call.type == "function_call"
    ]
  )

  final_response = await client.responses.create(
    model="gpt-4.1-mini",
    previous_response_id=response.id,
    input=tool_output
  )
  return final_response.output_text
