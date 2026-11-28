from utils import ask_llm

async def billing_agent(query: str):
  prompt = f"""
    You are a billing specialist.

    User Query:

    {query}
    """
  return await ask_llm(prompt)