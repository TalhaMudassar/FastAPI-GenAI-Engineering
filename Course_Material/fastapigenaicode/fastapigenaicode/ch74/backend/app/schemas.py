from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    prompt: str

class ProductRecommendation(BaseModel):
    name: str
    description: str
    price: float
    rating: float

class ChatResponse(BaseModel):
    answer: str
    recommendations: list[ProductRecommendation]