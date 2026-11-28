def get_weather(city: str) -> dict:
    """
    Simulated local tool function.
    In production, this would make an external HTTP request to a weather provider.
    """
    return {
        "city": city,
        "temperature": 32,
        "unit": "celsius",
        "condition": "Sunny",
    }