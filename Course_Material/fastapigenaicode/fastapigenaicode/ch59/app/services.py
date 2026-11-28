from app.llm.service import get_llm_provider

async def chat(message: str):
  llm = get_llm_provider()
  response = await llm.generate(prompt=message)
  return {"response": response}