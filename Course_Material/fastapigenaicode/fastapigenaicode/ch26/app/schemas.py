from pydantic import BaseModel

class SupportRequest(BaseModel):
    query: str

class RouteDecision(BaseModel):
    category: str
    confidence: float