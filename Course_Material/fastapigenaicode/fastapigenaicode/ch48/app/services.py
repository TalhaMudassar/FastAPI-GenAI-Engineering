from app.core.openai_client import client
from app.memory import memory
from app.schemas import ConversationResponse

async def chat(conversation_id: str, message: str) -> str:
  memory.add_message(
    conversation_id=conversation_id,
    role="user",
    content=message
  )
  messages = memory.get_messages(conversation_id=conversation_id)
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=messages,
    max_output_tokens=60
  
  )
  assistant_message = response.output_text
  memory.add_message(
    conversation_id=conversation_id, 
    role="assistant",
    content=assistant_message
    )
  return assistant_message

async def get_conversation(conversation_id: str) -> ConversationResponse:
  return ConversationResponse(
    messages=memory.get_messages(conversation_id)
  )

async def clear_conversation(conversation_id: str) -> None:
  memory.clear(conversation_id)