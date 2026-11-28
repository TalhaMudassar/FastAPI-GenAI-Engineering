from workflows.refund_workflow import run_refund_workflow

async def create_refund_request(customer_id: int, amount: float, reason: str):
  return await run_refund_workflow(
    customer_id=customer_id,
    amount=amount,
    reason=reason
  )

