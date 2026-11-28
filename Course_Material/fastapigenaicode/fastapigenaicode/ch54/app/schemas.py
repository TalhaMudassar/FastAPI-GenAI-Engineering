from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
  message: str

class ChatResponse(BaseModel):
  response: str
  allowed: bool
  reason: str | None = None

class GuardrailResult(BaseModel):
  allowed: bool
  reason: str | None