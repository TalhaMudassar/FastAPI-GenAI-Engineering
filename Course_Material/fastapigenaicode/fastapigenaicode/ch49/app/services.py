from app.core.openai_client import client
from app.memory_classifier import classify_memory
from app.memory_service import memory_service
from app.schemas import (
    ChatResponse,
    ClassifiedMemory,
)

async def chat(user_id: int, message: str) -> ChatResponse:
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=message
  )
  assistant_message = response.output_text

  memories: list[ClassifiedMemory] = (
    await classify_memory(
      user_message=message,
      assistant_message=assistant_message
    )
  )

  memory_service.save_memories(
    user_id=user_id,
    memories=memories
  )

  return ChatResponse(
    response=assistant_message,
    classified_memories=memories
  )

async def get_memories(user_id: int):
  return memory_service.get_memories(user_id=user_id)

async def search_memories(user_id: int, query: str):
  return memory_service.search_memories(user_id=user_id, query=query)

async def clear_memories(user_id: int):
  memory_service.clear_memories(user_id=user_id)