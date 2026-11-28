from dataclasses import dataclass
from utils import ask_llm
import asyncio
from agents.planner_agent import planner_agent
from agents.itinerary_agent import itinerary_agent
from agents.approval_agent import approval_agent

@dataclass
class TravelState:
    destination: str
    days: int
    budget: int
    hotels: str = ""
    flights: str = ""
    weather: str = ""
    itinerary: str = ""
    approval_required: bool = False
    status: str = "pending"

async def search_hotels(state: TravelState):
    prompt = f"""
    Suggest hotels in:

    {state.destination}

    Budget:
    {state.budget}
    """
    return await ask_llm(prompt)

async def search_flights(state: TravelState):
    prompt = f"""
    Suggest flights to:

    {state.destination}
    """
    return await ask_llm(prompt)

async def search_weather(state: TravelState):
    prompt = f"""
    Describe weather in:

    {state.destination}
    """
    return await ask_llm(prompt)

# Parallel Workflow
async def run_research(state: TravelState):
    state.hotels, state.flights, state.weather = await asyncio.gather(
        search_hotels(state),
        search_flights(state),
        search_weather(state)
    )
    return state

async def run_travel_workflow(
        destination: str,
        days: int,
        budget: int
):
    state = TravelState(
        destination=destination,
        days=days,
        budget=budget
    )
    state = await run_research(state)
    plan = await planner_agent(state)
    state.itinerary = await itinerary_agent(plan)
    state.approval_required = await approval_agent(state.budget)
    if state.approval_required:
        state.status = "pending_approval"
        return state
    state.status = "completed"

    return state