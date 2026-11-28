from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str

class ApprovalRequest(BaseModel):
    approval_id: str
    tool: str
    arguments: dict
    status: str

class ChatResponse(BaseModel):
    response: str
    approval_id: str | None = None

class ApprovalResponse(BaseModel):
    approval_id: str
    status: str
    tool_executed: bool
    result: str | None = None