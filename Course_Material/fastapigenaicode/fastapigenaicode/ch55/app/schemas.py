from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
  message: str

class ChatResponse(BaseModel):
  response: str
  input_allowed: bool
  output_allowed: bool
  reason: str | None = None

class GuardrailResult(BaseModel):
  allowed: bool
  reason: str | None