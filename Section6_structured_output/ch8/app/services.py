from openai import AsyncOpenAI
from core.config import settings
from schemas import CandidateInfo

client = AsyncOpenAI(api_key=settings.openai_key)


async def extract_information(prompt: str) -> CandidateInfo:
    """
    Nested Structured Output extraction:
    Parses nested models (CandidateInfo containing Education) directly from unstructured text.
    """
    response = await client.responses.parse(
        model="gpt-5.4-mini",  # Safe within your 2.5M daily free token allowance
        input=[
            {
                "role": "developer",
                "content": (
                    "Extract candidate details including name, optional email, and nested education credentials "
                    "(degree and university) strictly adhering to the schema."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        text_format=CandidateInfo,
        max_output_tokens=300,  # Guards quota against runaway completions
    )
    return response.output_parsed