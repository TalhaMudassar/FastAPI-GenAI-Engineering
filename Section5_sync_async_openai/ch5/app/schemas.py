from pydantic import BaseModel, Field


class PromptRequest(BaseModel):
    prompt: str = Field(..., description="The user prompt to generate text for")


class PromptResponse(BaseModel):
    response: str
    mode: str