import json 
from app.core.openai_client import client
from app.tools import TOOLS
from app.schemas import AgentRun, TrajectoryStep, ToolCall

SYSTEM_PROMPT = """
You are a helpful AI assistant.

You have access to these tools:

1. calculate
   Use this tool for mathematical calculations.

   Arguments:
   {
       "expression": "25 * 4"
   }

2. get_weather
   Use this tool when the user asks about weather.

   Arguments:
   {
       "city": "Delhi"
   }

Use a tool when it is necessary to answer the user.

Do not use unnecessary tools.
"""

MODEL_TOOLS = [
    {
        "type": "function",
        "name": "calculate",
        "description": "Calculate a mathematical expression.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression to calculate.",
                }
            },
            "required": ["expression"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "City name.",
                }
            },
            "required": ["city"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]

async def run_agent(user_input: str) -> AgentRun:
  trajectory: list[TrajectoryStep] = []
  tool_calls: list[ToolCall] = []
  input_items = [
      {
          "role": "user",
          "content": user_input,
      }
  ]
  trajectory.append(
      TrajectoryStep(
          type="user",
          content=user_input,
      )
  )
  while True:
    response = await client.responses.create(
      model="gpt-4.1-mini",
      instructions=SYSTEM_PROMPT,
      input=input_items,
      tools=MODEL_TOOLS
    )

    tool_call_found = False

    for item in response.output:
      if item.type == "function_call":
        tool_call_found = True
        tool_name = item.name
        arguments = json.loads(item.arguments)
        tool_call = ToolCall(
          tool=tool_name,
          arguments=arguments
        )
        tool_calls.append(tool_call)

        trajectory.append(
          TrajectoryStep(
            type="tool_call",
            content={
              "tool": tool_name,
              "arguments": arguments
            }
          )
        )
        tool_function = TOOLS.get(tool_name)
        if tool_function is None:
          tool_result = f"Unknown tool: {tool_name}"
        else:
          try:
            tool_result = tool_function(**arguments)
          except Exception as exc:
            tool_result = f"Tool execution erorr: {exc}"
        trajectory.append(
          TrajectoryStep(
            type="tool_result",
            content={
              "tool": tool_name,
              "result": tool_result
            }
          )
        )

        input_items.append(item.model_dump())

        input_items.append(
          {
            "type": "function_call_output",
             "call_id": item.call_id,
             "output": tool_result,
          }
        )

    if not tool_call_found:
      final_answer = response.output_text
      trajectory.append(
          TrajectoryStep(
            type="final_answer",
            content=final_answer
          )
        )
      return AgentRun(
          input=user_input,
          tool_calls=tool_calls,
          trajectory=trajectory,
          final_answer=final_answer,
      )