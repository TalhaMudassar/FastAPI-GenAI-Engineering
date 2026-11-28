from utils import ask_llm

async def editor_agent(draft: str):
  print("Editor Agent")
  prompt = f"""
    Improve this blog.

    Blog:

    {draft}
    """

  return await ask_llm(prompt)