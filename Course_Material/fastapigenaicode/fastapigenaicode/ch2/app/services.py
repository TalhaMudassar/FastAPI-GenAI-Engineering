from core.config import settings
from openai import OpenAI

client = OpenAI(api_key=settings.openai_key)

# Zero-shot

def generate_zero_shot(prompt:str):
  response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
    # input=[
    #     {
    #         "role": "user",
    #         "content": prompt
    #     }
    # ]
  )
  return response.output_text

# Few-shot

def generate_few_shot(prompt: str):
  response = client.responses.create(
    model="gpt-4.1-mini",
    input=[
        {
            "role": "user",
            "content": "Write a professional leave email"
        },
        {
            "role": "assistant",
            "content": """
                Subject: Leave Request

                Dear Manager,

                I would like to request leave for personal reasons.

                Thank you.
                """
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
  )
  return response.output_text