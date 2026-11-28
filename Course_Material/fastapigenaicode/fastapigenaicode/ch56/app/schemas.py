from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
  message: str

class ChatResponse(BaseModel):
  response: str
  tool: str | None = None
  tool_executed: bool
  tool_allowed: bool
  reason: str | None = None

class ToolGuardrailResult(BaseModel):
  allowed: bool
  reason: str | None = None