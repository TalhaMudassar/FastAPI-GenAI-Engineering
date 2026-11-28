from pydantic import BaseModel, Field


class PromptRequest(BaseModel):
    # User prompt that may trigger either tool or be answered directly
    prompt: str = Field(..., example="What is 25 * 4?")


class PromptResponse(BaseModel):
    # Formatted API response schema
    response: str