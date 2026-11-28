from app.memory import MEMORY

async def stateless_reply(message: str):
    return {
        "reply": f"You said: {message}"
    }

async def stateful_reply(user_id: str, message: str):
    if user_id not in MEMORY:
        MEMORY[user_id] = []
    MEMORY[user_id].append(message)
    return {
        "reply": f"I remember you said: {message}",
        "history": MEMORY[user_id]
    }

async def get_history(user_id: str):
    return MEMORY.get(user_id, [])

async def clear_history(user_id: str):
    MEMORY.pop(user_id, None)