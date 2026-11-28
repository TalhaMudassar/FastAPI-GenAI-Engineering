def send_email(recipient, message):
    return f"Email sent to {recipient}: {message}"

TOOLS = {
    "send_email": send_email,
}