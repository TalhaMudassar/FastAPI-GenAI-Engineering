from app.approval import get_approval
from fastapi import HTTPException
from app.tools import TOOLS
from app.schemas import ApprovalResponse

async def get_apr(approval_id: str):
  approval = get_approval(approval_id)
  if approval is None:
    raise HTTPException(status_code=404, detail="Approval request not found.")
  return approval

async def apr(approval_id: str):
  approval = get_approval(approval_id)
  if approval is None:
    raise HTTPException(status_code=404, detail="Approval request not found.")
  if approval.status != "pending":
    raise HTTPException(status_code=400, detail="Approval is no longer pending.")
  approval.status = "approved"
  tool_function = TOOLS.get(approval.tool)
  if tool_function is None:
    raise HTTPException(status_code=400, detail="Tool not found.")
  result = tool_function(**approval.arguments)
  return ApprovalResponse(
    approval_id=approval_id,
    status="approved",
    tool_executed=True,
    result=result,
  )

async def apr_reject(approval_id: str):
  approval = get_approval(approval_id)
  if approval is None:
    raise HTTPException(status_code=404, detail="Approval request not found.")
  if approval.status != "pending":
    raise HTTPException(status_code=400, detail="Approval is no longer pending.")
  approval.status = "rejected"
  return ApprovalResponse(
    approval_id=approval_id,
    status="rejected",
    tool_executed=False,
    result=None,
  )