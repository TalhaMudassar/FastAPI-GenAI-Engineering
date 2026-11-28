from schemas import RefundAssessment
from core.openai_client import client

async def eval_refund(amount: float, reason:str):
  response = await client.responses.parse(
    model="gpt-4.1-mini",
    input=f"""
    You are a refund risk analyst.

    Analyze the refund request.

    Amount:
    {amount}

    Reason:
    {reason}

    Rules:

    - Small refunds (less than 5000) are usually low risk.
    - Large refunds may require human approval.
    - Fraud indicators should increase risk.

    Return:

    1. risk_level
    2. requires_approval
    3. explanation
    """,
        text_format=RefundAssessment
    )

  return response.output_parsed