from openai import AsyncOpenAI
from core.config import settings

client = AsyncOpenAI(api_key=settings.openai_key)


def build_user_prompt(task: str, context: str, output_format: str) -> str:
    """Combines runtime parameters into a structured prompt."""
    return f"""### TASK
{task}

### CONTEXT
{context}

### OUTPUT FORMAT
{output_format}"""


async def generate_production_response(
    role: str,
    task: str,
    context: str,
    constraints: str,
    output_format: str,
) -> str:
    """
    Executes a structured 5-part production prompt framework:
    1. Identity / Role (developer directive)
    2. Constraints (developer guardrails)
    3. Task (user instruction)
    4. Context (background parameters)
    5. Output Format (structure expectations)
    """
    user_content = build_user_prompt(
        task=task,
        context=context,
        output_format=output_format,
    )

    response = await client.responses.create(
        model="gpt-5.4-mini", 
        input=[
            {
                "role": "developer",
                "content": f"You are a {role}. Follow these constraints strictly:\n{constraints}",
            },
            {
                "role": "user",
                "content": user_content,
            },
        ],
        max_output_tokens=300,
    )

    return response.output_text.strip()