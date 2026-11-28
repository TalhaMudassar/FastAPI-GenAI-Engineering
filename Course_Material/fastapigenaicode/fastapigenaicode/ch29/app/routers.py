from fastapi import APIRouter
from schemas import TravelRequest
from services import execute_workflow

router = APIRouter()

@router.post("/travel-plan")
async def travel_plan(request: TravelRequest):
  result = await execute_workflow(
    workflow_name="travel",
    payload={
      "destination": request.destination,
      "days": request.days,
      "budget": request.budget
    }
    
  )
  return result
