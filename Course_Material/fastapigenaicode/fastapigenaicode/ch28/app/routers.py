from fastapi import APIRouter
from schemas import RefundRequest
from services import create_refund_request

router = APIRouter()

@router.post("/refund")
async def refund(payload: RefundRequest):
  result = await create_refund_request(
    customer_id=payload.customer_id,
    amount=payload.amount,
    reason=payload.reason
  )
  return result
