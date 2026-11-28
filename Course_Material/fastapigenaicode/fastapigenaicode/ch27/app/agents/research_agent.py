from utils import ask_llm

async def research_agent(topic: str):
  print("Research Agent")
  prompt = f"""
    Research the topic.

    Topic:

    {topic}

    Give detailed research notes.
    """

  return await ask_llm(prompt)