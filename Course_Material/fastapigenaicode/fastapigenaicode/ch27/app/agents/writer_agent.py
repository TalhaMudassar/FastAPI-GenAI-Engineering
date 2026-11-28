from utils import ask_llm

async def writer_agent(topic: str, research: str):
  print("Writer Agent")
  prompt = f"""
    Write a blog.

    Topic:

    {topic}

    Research:

    {research}
    """

  return await ask_llm(prompt)