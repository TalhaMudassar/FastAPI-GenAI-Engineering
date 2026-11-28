from workflows.travel_workflow import run_travel_workflow

async def create_trip_plan(destination: str):
  return await run_travel_workflow(destination)