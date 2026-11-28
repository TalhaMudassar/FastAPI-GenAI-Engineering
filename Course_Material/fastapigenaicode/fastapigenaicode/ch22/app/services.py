import json

from agents.planner_agent import create_plan
from agents.executor_agent import execute_task

async def run_plan(goal: str):
    plan = await create_plan(goal)
    tasks = json.loads(plan)
    results = []
    for task in tasks:
        print(task)
        result = await execute_task(task)
        results.append({
            "task": task,
            "result": result
        })
    return results