from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    conversation_id: str = Field(
        ...,
        description="Unique conversation identifier.",
        examples=["chat_001"],
    )

    message: str = Field(
        ...,
        description="User message.",
        examples=["Hello"],
    )

class ChatResponse(BaseModel):
    response: str = Field(
        ...,
        description="Assistant response.",
    )

class ConversationResponse(BaseModel):
    messages: list[dict]