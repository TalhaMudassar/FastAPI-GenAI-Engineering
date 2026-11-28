from pydantic import BaseModel

class UploadDocumentResponse(BaseModel):
    filename: str
    message: str
    
class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str
    sources: list[str]