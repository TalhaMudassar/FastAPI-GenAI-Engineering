from pydantic import BaseModel

class RolePromptRequest(BaseModel):
    role: str
    prompt: str
