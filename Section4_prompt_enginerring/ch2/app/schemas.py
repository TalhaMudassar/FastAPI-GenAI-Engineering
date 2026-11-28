from pydantic import BaseModel, Field


class PromptRequest(BaseModel):
    prompt: str = Field(..., description="The user prompt to evaluate")


class PromptResponse(BaseModel):
    response: str