from pydantic import BaseModel, Field


class Prompting(BaseModel):
    prompt: str = Field(
        ...,
        description="Enter your prompt",
        example="Explain streaming in FastAPI in 3 bullet points.",
    )