from pydantic import BaseModel

class RefundRequest(BaseModel):
    customer_id: int
    amount: float
    reason: str

class RefundAssessment(BaseModel):
    risk_level: str
    requires_approval: bool
    explanation: str