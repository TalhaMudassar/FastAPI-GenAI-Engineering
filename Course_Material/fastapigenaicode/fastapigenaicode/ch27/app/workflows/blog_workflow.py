from dataclasses import dataclass
from agents.research_agent import research_agent
from agents.writer_agent import writer_agent
from agents.editor_agent import editor_agent
from agents.seo_agent import seo_agent

@dataclass
class BlogWorkflowState:

    topic: str

    research: str = ""

    draft: str = ""

    edited_blog: str = ""

    final_blog: str = ""

async def run_blog_workflow(topic: str):
    state = BlogWorkflowState(topic=topic)
    state.research = await research_agent(state.topic)
    state.draft = await writer_agent(state.topic, state.research)
    state.edited_blog = await editor_agent(state.draft)
    state.final_blog = await seo_agent(state.edited_blog)
    return state