from dataclasses import dataclass
from utils import ask_llm

@dataclass
class BlogWorkdlowState:
  topic: str
  research: str = ""
  outline: str = ""
  draft: str = ""
  review: str = ""

async def research_step(state: BlogWorkdlowState):
  prompt = f"""
    Research the topic below.

    Topic:
    {state.topic}

    Give key points only.
    """
  state.research = await ask_llm(prompt)
  return state

async def outline_step(state: BlogWorkdlowState):
  prompt = f"""
    Create a blog outline.

    Topic:
    {state.topic}

    Research:
    {state.research}
    """
  state.outline = await ask_llm(prompt)
  return state

async def draft_step(state: BlogWorkdlowState):
  prompt = f"""
    Write a complete blog.

    Topic:
    {state.topic}

    Outline:
    {state.outline}
    """
  state.draft = await ask_llm(prompt)
  return state

async def review_step(state: BlogWorkdlowState):
  prompt = f"""
    Improve the blog.

    Blog:

    {state.draft}
    """
  state.review = await ask_llm(prompt)
  return state

async def run_blog_workflow(topic: str):
  state = BlogWorkdlowState(topic=topic)
  state = await research_step(state)
  state = await outline_step(state)
  state = await draft_step(state)
  state = await review_step(state)
  return state.review

