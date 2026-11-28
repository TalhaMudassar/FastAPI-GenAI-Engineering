async def get_weather(city: str):
    weather_data = {
        "delhi": "35°C, Sunny",
        "mumbai": "30°C, Humid",
        "kolkata": "32°C, Cloudy",
        "patna": "34°C, Partly Cloudy",
    }

    return weather_data.get(
        city.lower(),
        "Weather data not available"
    )