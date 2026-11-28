from pydantic import BaseModel

class Education(BaseModel):
    degree: str
    university: str

class CandidateInfo(BaseModel):
    name: str
    email: str
    education: Education

class PromptRequest(BaseModel):
    prompt: str