import asyncio


async def get_weather(city: str):
    weather_data = {
        "Delhi": 32,
        "Mumbai": 28,
        "Kolkata": 30
    }
    return {
        "city": city,
        "temperature": weather_data.get(city)
    }

async def calculate(expression: str):
    return {
        "result": eval(expression)
    }