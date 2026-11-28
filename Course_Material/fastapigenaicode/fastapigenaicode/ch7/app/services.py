from core.config import settings
from openai import OpenAI
from schemas import CandidateInfo

client = OpenAI(api_key=settings.openai_key)

def extract_information(prompt: str):
  response = client.responses.parse(
    model="gpt-4.1-mini",
    input=[
      {
        "role": "developer",
        "content": "Extract candidate information."
      },
      {
        "role":"user",
        "content": prompt
      }
    ],
    text_format=CandidateInfo
  )
  return response.output_parsed
