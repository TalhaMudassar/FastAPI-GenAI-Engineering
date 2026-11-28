from pydantic import BaseModel, Field


class PromptRequest(BaseModel):
    # Request body schema expecting a prompt string
    prompt: str = Field(..., example="What is the weather in Lahore?")


class PromptResponse(BaseModel):
    # Structured response model returning the final text
    response: str