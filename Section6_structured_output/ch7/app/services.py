from openai import AsyncOpenAI
from core.config import settings
from schemas import CandidateInfo

client = AsyncOpenAI(api_key=settings.openai_key)


async def extract_information(prompt: str) -> CandidateInfo:
    """
    Extracts structured candidate data.
    If no email is present in the text, the model returns null for the email field.
    """
    response = await client.responses.parse(
        model="gpt-5.4-mini",  # Fits within the 2.5M daily free token allowance
        input=[
            {
                "role": "developer",
                "content": (
                    "Extract candidate details matching the requested schema. "
                    "If the email address is not mentioned in the text, set email to null."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        text_format=CandidateInfo,
        max_output_tokens=250,  # Guards quota against runaway completions
    )
    return response.output_parsed