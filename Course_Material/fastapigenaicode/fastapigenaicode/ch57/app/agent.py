import json
from app.core.openai_client import client
from app.schemas import ChatResponse
from app.approval import create_approval

MODEL_TOOLS = [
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

You have access to one tool:

send_email
Use this tool when the user asks you to send an email.

Do not send an email yourself.
The application will handle tool execution.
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
        approval = create_approval(tool=tool_name, arguments=arguments)
        return ChatResponse(
            response="This action requires human approval.",
            approval_id=approval.approval_id
        )
    return ChatResponse(response=response.output_text)

  

      

