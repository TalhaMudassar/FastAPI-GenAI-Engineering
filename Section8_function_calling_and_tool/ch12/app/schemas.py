from pydantic import BaseModel, Field


class PromptRequest(BaseModel):
    prompt: str = Field(..., example="What is the temperature in Lahore?")


class WeatherResponse(BaseModel):
    answer: str = Field(..., description="The final conversational response from the model")