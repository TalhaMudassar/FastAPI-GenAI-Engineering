from dataclasses import dataclass
from utils import ask_llm
import asyncio

@dataclass
class TravelWorkflowState:
    destination: str
    hotels: str = ""
    flights: str = ""
    weather: str = ""
    recommendation: str = ""

async def search_hotels(state: TravelWorkflowState):
    prompt = f"""
    Suggest top hotels in:

    {state.destination}
    """
    state.hotels = await ask_llm(prompt)
    return state.hotels

async def search_flights(state: TravelWorkflowState):
    prompt = f"""
    Suggest flight options for:

    {state.destination}
    """
    state.flights = await ask_llm(prompt)
    return state.flights

async def search_weather(state: TravelWorkflowState):
    prompt = f"""
    Describe weather conditions in:

    {state.destination}
    """
    state.weather = await ask_llm(prompt)
    return state.weather

async def generate_recommendation(state: TravelWorkflowState):
  prompt = f"""
      Destination:
      {state.destination}

      Hotels:
      {state.hotels}

      Flights:
      {state.flights}

      Weather:
      {state.weather}
      Create a travel recommendation.
  """
  state.recommendation = await ask_llm(prompt)
  return state
  

async def run_travel_workflow(destination: str):
    state = TravelWorkflowState(destination=destination)
    hotels, flights, weather = await asyncio.gather(
        search_hotels(state),
        search_flights(state),
        search_weather(state)
    )
    state.hotels = hotels
    state.flights = flights
    state.weather = weather

    state = await generate_recommendation(state)

    return state

