from pydantic import BaseModel

class TravelRequest(BaseModel):
    destination: str