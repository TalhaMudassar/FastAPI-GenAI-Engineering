from core.openai_client import client

async def ask_llm(prompt: str):
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
  )
  return response.output_text