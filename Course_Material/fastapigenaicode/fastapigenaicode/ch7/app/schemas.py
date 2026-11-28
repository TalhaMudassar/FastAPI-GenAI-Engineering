from pydantic import BaseModel
from typing import Optional

class CandidateInfo(BaseModel):
    name: str
    email: str
    # email: Optional[str] = None
    skills: list[str]

class PromptRequest(BaseModel):
    prompt: str