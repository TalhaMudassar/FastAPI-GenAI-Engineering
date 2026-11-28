import uuid
from app.schemas import ApprovalRequest

APPROVALS: dict[str, ApprovalRequest] = {}

def create_approval(tool: str, arguments: dict) -> ApprovalRequest:
  approval_id = f"apr_{uuid.uuid4().hex[:8]}"
  approval = ApprovalRequest(
    approval_id=approval_id,
    tool=tool,
    arguments=arguments,
    status="pending"
  )
  APPROVALS[approval_id] = approval
  return approval

def get_approval(approval_id: str) -> ApprovalRequest | None:
  return APPROVALS.get(approval_id)