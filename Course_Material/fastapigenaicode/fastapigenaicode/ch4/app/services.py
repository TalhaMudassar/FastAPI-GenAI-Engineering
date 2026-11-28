from core.config import settings
from openai import OpenAI

client = OpenAI(api_key=settings.openai_key)

def build_production_prompt(
    role:str,
    task:str,
    context:str,
    constraints:str,
    output_format:str
) -> str:
  return f"""
Role: {role}
Task: {task}
Context: {context}
Constraints: {constraints}
Output Format: {output_format}
  """

async def generate_production_response(
    role: str,
    task: str,
    context: str,
    constraints: str,
    output_format: str
):
  prompt = build_production_prompt(
    role=role,
    task=task,
    context=context,
    constraints=constraints,
    output_format=output_format
  )
  response = client.responses.create(
    model="gpt-4.1-mini",
    input=[
      {
        "role":"user",
        "content": prompt
      }
    ]
  )
  return response.output_text