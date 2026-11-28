from pydantic import BaseModel, Field


class PromptRequest(BaseModel):
    # Accepts the prompt text to test which tool the model selects
    prompt: str = Field(..., example="what is the weather in lahore ?")