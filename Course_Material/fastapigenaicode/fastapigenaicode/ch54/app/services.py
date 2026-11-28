from app.core.openai_client import client
from app.schemas import ChatResponse
from app.guardrail import check_input

async def chat(user_input: str) -> ChatResponse:
  guardrail_result = await check_input(user_input)
  if not guardrail_result.allowed:
    return ChatResponse(
      response="Your request was blocked.",
      allowed=False,
      reason=guardrail_result.reason
    )

  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=user_input
  )

  return ChatResponse(
    response=response.output_text,
    allowed=True
  )