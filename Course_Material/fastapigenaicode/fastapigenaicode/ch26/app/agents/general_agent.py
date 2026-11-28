from utils import ask_llm

async def general_agent(query: str):
  prompt = f"""
    You are a general agent you have all information.

    User Query:

    {query}
    """
  return await ask_llm(prompt)