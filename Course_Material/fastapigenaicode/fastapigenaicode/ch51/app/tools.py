def calculate(expression: str) -> str:
  try:
    result = eval(expression)
    return str(result)
  
  except Exception as exc:
    return f"Calculation error: {exc}"

def get_weather(city: str) -> str:
  weather_data = {
    "Delhi": "32°C and Sunny",
    "Mumbai": "29°C and Cloudy",
    "Kolkata": "31°C and Humid",
  }
  return weather_data.get(city, f"weather data not available for {city}")

TOOLS = {
  "calculate": calculate,
  "get_weather": get_weather
}
