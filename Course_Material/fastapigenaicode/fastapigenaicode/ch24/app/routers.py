from fastapi import APIRouter
from schemas import TravelRequest
from services import create_trip_plan

router = APIRouter()

@router.post("/travel-plan")
async def travel_plan(payload: TravelRequest):
  result = await create_trip_plan(payload.destination)
  return result
