from core.openai_client import client

async def create_plan(goal: str):
    response = await client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "developer",
                "content": """
                You are an expert planner.

                Create a step-by-step plan for the user's goal.

                Rules:
                - Break the goal into actionable tasks.
                - Return only a JSON array.
                - Do not return explanations.

                Output Format:
                [
                    "Task 1",
                    "Task 2"
                ]
                """
            },
            {
                "role": "user",
                "content": goal
            }
        ]
    )

    return response.output_text