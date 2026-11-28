from utils import ask_llm

async def seo_agent(content: str):
    print("SEO Agent")
    prompt = f"""
    Optimize for SEO.

    Content:

    {content}
    """

    return await ask_llm(prompt)