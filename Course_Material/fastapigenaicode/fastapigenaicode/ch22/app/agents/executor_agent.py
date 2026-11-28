from core.openai_client import client


async def execute_task(task: str):

    response = await client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "developer",
                "content": """
                You are an expert assistant.

                Complete the task provided by the user.

                Rules:
                - Focus only on the given task.
                - Return the result directly.
                - Do not explain your reasoning.
                """
            },
            {
                "role": "user",
                "content": task
            }
        ]
    )

    return response.output_text