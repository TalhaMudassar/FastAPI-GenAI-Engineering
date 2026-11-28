from workflows.blog_workflow import run_blog_workflow

async def generate_blog(topic: str):
  return await run_blog_workflow(topic)

