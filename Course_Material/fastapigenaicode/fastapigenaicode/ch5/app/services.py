# Sync OpenAI
from core.config import settings
from openai import OpenAI

client = OpenAI(api_key=settings.openai_key)

def generate_text(prompt: str):

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text