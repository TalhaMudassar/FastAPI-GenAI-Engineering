def get_weather(city: str):
    return {
        "city": city,
        "temperature": 32
    }

def calculate(expression: str):
    return {
        "result": eval(expression)
    }