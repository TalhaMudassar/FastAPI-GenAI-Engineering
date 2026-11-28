from utils import ask_llm

async def technical_agent(query: str):
  prompt = f"""
    You are a technical support specialist.

    User Query:

    {query}
    """
  return await ask_llm(prompt)