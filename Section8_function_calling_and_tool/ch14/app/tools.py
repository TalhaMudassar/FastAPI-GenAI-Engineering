def get_weather(city: str) -> dict:
    """
    Tool 1: Simulated weather fetching function.
    """
    return {
        "city": city,
        "temperature": 32,
        "unit": "celsius",
        "condition": "Sunny",
    }


def calculate(expression: str) -> dict:
    """
    Tool 2: Mathematical expression calculation.
    """
    try:
        # Evaluates simple math strings like '20 * 5'
        result = eval(expression, {"__builtins__": None}, {})
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}