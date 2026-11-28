from pydantic import BaseModel

class TaskRequest(BaseModel):
    goal: str