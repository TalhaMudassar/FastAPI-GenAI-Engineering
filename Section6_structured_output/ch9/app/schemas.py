from enum import Enum
from pydantic import BaseModel, Field


class TicketCategory(str, Enum):
    BILLING = "billing"
    TECHNICAL = "technical"
    GENERAL = "general"


class TicketClassification(BaseModel):
    category: TicketCategory = Field(
        ...,
        description="The predicted category for the support ticket",
    )


class PromptRequest(BaseModel):
    prompt: str = Field(
        ...,
        description="The customer support ticket text to classify",
        example="My credit card was charged twice for the monthly subscription.",
    )