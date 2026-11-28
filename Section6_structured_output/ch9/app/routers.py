from fastapi import APIRouter
from schemas import PromptRequest, TicketClassification
from services import classify_ticket

router = APIRouter()


@router.post("/classify-ticket", response_model=TicketClassification)
async def classify_ticket_endpoint(payload: PromptRequest):
    result = await classify_ticket(payload.prompt)
    return result