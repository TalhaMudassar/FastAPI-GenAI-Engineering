from fastapi import APIRouter, Response, status
from app.schemas import ChatRequest, ChatResponse, ConversationResponse
from app.services import chat, clear_conversation, get_conversation

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_api(request: ChatRequest) -> ChatResponse:
  assistant_response = await chat(
    conversation_id=request.conversation_id,
    message=request.message
  )
  return ChatResponse(response=assistant_response)

@router.get("/chat/{conversation_id}", response_model=ConversationResponse)
async def conversation_api(conversation_id: str) -> ConversationResponse:
  return await get_conversation(conversation_id)

@router.delete("/chat/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def clear_chat(conversation_id: str):
  await clear_conversation(conversation_id)
  return Response(status_code=status.HTTP_204_NO_CONTENT)