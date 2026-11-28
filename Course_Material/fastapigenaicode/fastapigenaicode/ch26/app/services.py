from workflows.routing_workflow import run_support_workflow

async def process_query(query: str):
  return await run_support_workflow(query)