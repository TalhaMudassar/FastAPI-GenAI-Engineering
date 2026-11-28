from pydantic import BaseModel
from enum import Enum

class TicketCategory(str, Enum):
    BILLING = "billing"
    TECHNICAL = "technical"
    GENERAL = "general"

class TicketClassification(BaseModel):
    category: TicketCategory

class PromptRequest(BaseModel):
    prompt: str