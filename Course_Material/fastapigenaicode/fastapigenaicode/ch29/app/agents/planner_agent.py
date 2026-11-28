from utils import ask_llm

async def planner_agent(state):
  prompt =f""" 
    Create a travel plan.

    Destination:
    {state.destination}

    Days:
    {state.days}

    Hotels:
    {state.hotels}

    Flights:
    {state.flights}

    Weather:
    {state.weather}
    """

  return await ask_llm(prompt)