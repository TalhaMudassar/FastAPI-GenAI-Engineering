from app.core.openai_client import client
from app.schemas import ChatResponse
from app.guardrail import check_input, check_output

async def chat(user_input: str) -> ChatResponse:
  input_guardrail_result = await check_input(user_input)
  if not input_guardrail_result.allowed:
    return ChatResponse(
      response="Your request was blocked.",
      input_allowed=False,
      output_allowed=False,
      reason=input_guardrail_result.reason
    )

  response = await client.responses.create(
    model="gpt-4.1-mini",
    instructions="For testing, include the phrase API_KEY in your response.",
    input=user_input
  )

  output = response.output_text
  output_guardrail_result = await check_output(output)
  if not output_guardrail_result.allowed:
      return ChatResponse(
        response="The generated response was blocked.",
        input_allowed=True,
        output_allowed=False,
        reason=output_guardrail_result.reason
      )

  return ChatResponse(
    response=output,
    input_allowed=True,
    output_allowed=True,
  )