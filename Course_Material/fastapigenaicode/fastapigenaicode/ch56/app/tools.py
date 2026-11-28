def calculate(expression):
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Calculation error: {e}"

def send_email(recipient, message):
    return f"Email sent to {recipient}: {message}"

TOOLS = {
    "calculate": calculate,
    "send_email": send_email,
}