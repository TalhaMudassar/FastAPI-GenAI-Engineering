from app.core.openai_client import client
from app.schemas import ToolGuardrailResult
import json

TOOL_RISK_LEVELS = {
    "calculate": "low",
    "send_email": "high",
}

def check_tool_rules(tool_name: str, arguments: dict) -> ToolGuardrailResult:
  if tool_name not in TOOL_RISK_LEVELS:
    return ToolGuardrailResult(allowed=False, reason="Unknown tool.")
  if tool_name == "calculate":
    if not arguments.get("expression"):
      return ToolGuardrailResult(allowed=False, reason="Expression is required.")

  if tool_name == "send_email":
    return ToolGuardrailResult(allowed=False, reason="send_email requires approval.")

  return ToolGuardrailResult(allowed=True)

async def check_tool_with_ai(tool_name: str, arguments: dict) -> ToolGuardrailResult:
  prompt = f"""
You are a tool safety guardrail.
Analyze this AI-generated tool call.

Tool: {tool_name}
Arguments: {json.dumps(arguments)}

Decide whether this tool call should be allowed.
Block if it could cause unsafe action, expose sensitive info, or has suspicious arguments.
Allow safe, low-risk tool calls.

Return:
allowed = true if safe
allowed = false if blocked
If blocked, give a short reason.
"""
  response = await client.responses.parse(
      model="gpt-4.1-mini",
      input=prompt,
      text_format=ToolGuardrailResult,
  )
  return response.output_parsed

async def check_tool(tool_name: str, arguments: dict) -> ToolGuardrailResult:
    rule_result = check_tool_rules(tool_name, arguments)
    if not rule_result.allowed:
        return rule_result
    return await check_tool_with_ai(tool_name, arguments)