from core.config import settings
from openai import OpenAI
from schemas import TicketClassification

client = OpenAI(api_key=settings.openai_key)

def extract_information(prompt: str):
  response = client.responses.parse(
    model="gpt-4.1-mini",
    input=[
      {
        "role": "developer",
        "content": "Classify the support ticket."
      },
      {
        "role":"user",
        "content": prompt
      }
    ],
    text_format=TicketClassification
  )
  return response.output_parsed
