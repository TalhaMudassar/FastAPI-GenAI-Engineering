from core.config import settings
from openai import OpenAI

client = OpenAI(api_key=settings.openai_key)

def generate_role_based_response(
    role: str,
    prompt: str
):
  response = client.responses.create(
    model="gpt-4.1-mini",
    input=[
      {
        "role": "developer",
        "content": f"You are a {role}"
      },
      {
        "role": "user",
        "content": prompt
      }
    ]
  )
  return response.output_text