from pydantic import BaseModel

class WorkflowRequest(BaseModel):
    topic: str