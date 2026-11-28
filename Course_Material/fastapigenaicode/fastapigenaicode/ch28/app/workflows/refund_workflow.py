from dataclasses import dataclass
from agents.refund_agent import eval_refund

@dataclass
class RefundState:

    customer_id: int

    amount: float

    reason: str

    risk_level: str = ""

    requires_approval: bool = False

    status: str = ""

    explanation: str = ""

async def assess_risk(state: RefundState):
    result = await eval_refund(amount = state.amount, reason = state.reason)
    state.risk_level = result.risk_level
    state.requires_approval = result.requires_approval
    state.explanation = result.explanation
    return state

async def request_approval(state: RefundState):
    state.status = "pending_approval"
    return state

async def auto_approve(state: RefundState):
    state.status = "approved"
    return state

async def process_refund(state: RefundState):
    state.status = "processed"
    return state
    
async def run_refund_workflow(customer_id: int, amount: float, reason: str):
    state = RefundState(
        customer_id=customer_id,
        amount=amount,
        reason=reason
    )
    state = await assess_risk(state)
    if state.requires_approval:
        state = await request_approval(state)
        return state
    state = await auto_approve(state)
    state = await process_refund(state)
    return state