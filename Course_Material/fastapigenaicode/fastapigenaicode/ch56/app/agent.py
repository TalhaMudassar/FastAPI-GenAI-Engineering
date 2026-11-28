import json

from app.core.openai_client import client
from app.guardrail import check_tool
from app.schemas import ChatResponse
from app.tools import TOOLS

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
                    "description": "Mathematical expression.",
                }
            },
            "required": ["expression"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "send_email",
        "description": "Send an email to a recipient.",
        "parameters": {
            "type": "object",
            "properties": {
                "recipient": {
                    "type": "string",
                    "description": "Email recipient.",
                },
                "message": {
                    "type": "string",
                    "description": "Email message.",
                },
            },
            "required": [
                "recipient",
                "message",
            ],
            "additionalProperties": False,
        },
        "strict": True,
    },
]

SYSTEM_PROMPT = """
You are a helpful AI agent.

You have access to these tools:

1. calculate
   Use this tool for mathematical calculations.

2. send_email
   Use this tool when the user asks you to send an email.

Use tools when necessary.
"""

async def run_agent(user_input: str) -> ChatResponse:
  response = await client.responses.create(
        model="gpt-4.1-mini",
        instructions=SYSTEM_PROMPT,
        input=user_input,
        tools=MODEL_TOOLS,
    )
  for item in response.output:
    if item.type == "function_call":
      tool_name = item.name
      arguments = json.loads(item.arguments)
      guardrail_result = await check_tool(
        tool_name,
        arguments,
      )
      if not guardrail_result.allowed:
        return ChatResponse(
            response="Tool execution was blocked.",
            tool=tool_name,
            tool_executed=False,
            tool_allowed=False,
            reason=guardrail_result.reason,
        )
      tool_function = TOOLS.get(tool_name)

      if tool_function is None:
        return ChatResponse(
            response="Tool execution was blocked.",
            tool=tool_name,
            tool_executed=False,
            tool_allowed=False,
            reason="Tool not found.",
        )
      tool_result = tool_function(**arguments)
      final_response = await client.responses.create(
          model="gpt-4.1-mini",
          instructions=SYSTEM_PROMPT,
          input=[
              {
                  "role": "user",
                  "content": user_input,
              },
              *response.output,
              {
                  "type": "function_call_output",
                  "call_id": item.call_id,
                  "output": tool_result,
              },
          ],
          tools=MODEL_TOOLS,
      )
      return ChatResponse(
          response=final_response.output_text,
          tool=tool_name,
          tool_executed=True,
          tool_allowed=True,
      )
  return ChatResponse(
      response=response.output_text,
      tool=None,
      tool_executed=False,
      tool_allowed=True,
  )

