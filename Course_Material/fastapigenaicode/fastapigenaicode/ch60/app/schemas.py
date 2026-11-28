from pydantic import BaseModel

class ChatRequest(BaseModel):
  message: str
  task: str

# # Rule Based and LLM Based Model Routing
# class ChatRequest(BaseModel):
#   message: str