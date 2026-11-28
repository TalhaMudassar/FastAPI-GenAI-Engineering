from app.core.openai_client import client
from app.schemas import WorkflowRun, WorkflowStep

async def classify_input(user_input: str) -> str:
    response = await client.responses.create(
        model="gpt-4.1-mini",
         input=f"""
Classify the customer request into exactly one category:

billing
technical
general

Classification rules:

- billing:
  Use this category for subscription cancellation,
  payment, billing, invoices, refunds, plans,
  or subscription-related requests.

- technical:
  Use this category for login problems, bugs,
  errors, technical issues, or application problems.

- general:
  Use this category for general questions that do not
  belong to billing or technical support.

User request:
{user_input}

Return only one category:
billing
technical
general
"""
    )
    return response.output_text.strip().lower()


async def generate_response(user_input: str, route: str) -> str:
    response = await client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
You are a customer support assistant.

Category:
{route}

User request:
{user_input}

Provide a helpful and concise response.
""",
    )

    return response.output_text


async def validate_response(answer: str) -> str:
    response = await client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
Check the following customer support response.

Response:
{answer}

If the response is appropriate, return:
passed

Otherwise return:
failed

Return only one word.
""",
    )
    return response.output_text.strip().lower()


async def run_workflow(user_input: str) -> WorkflowRun:
    steps: list[WorkflowStep] = []

    category = await classify_input(user_input)
    
    steps.append(
        WorkflowStep(
            name="classify",
            output=category,
        )
    )
    if category == "billing":
        route = "billing"

    elif category == "technical":
        route = "technical_support"

    else:
        route = "general"

    steps.append(
        WorkflowStep(
            name="route",
            output=route,
        )
    )
    answer = await generate_response(
        user_input=user_input,
        route=route,
    )

    steps.append(
        WorkflowStep(
            name="generate",
            output=answer,
        )
    )
    validation = await validate_response(answer)
    steps.append(
        WorkflowStep(
            name="validate",
            output=validation,
        )
    )
    return WorkflowRun(
        input=user_input,
        steps=steps,
        route=route,
        final_answer=answer,
    )