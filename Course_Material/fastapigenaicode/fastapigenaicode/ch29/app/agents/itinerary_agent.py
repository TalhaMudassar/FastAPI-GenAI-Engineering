from utils import ask_llm

async def itinerary_agent(plan: str):
  prompt = f"""
    Create detailed itinerary.

    Plan:

    {plan}
    """

  return await ask_llm(prompt)