from utils import ask_llm

async def sales_agent(query: str):
  prompt = f"""
    You are a sales specialist.

    User Query:

    {query}
    """
  return await ask_llm(prompt)