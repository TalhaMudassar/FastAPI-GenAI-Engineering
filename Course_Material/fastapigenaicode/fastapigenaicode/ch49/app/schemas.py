from pydantic import BaseModel, Field
from typing import Literal

MemoryType = Literal[
    "episodic",
    "semantic",
    "procedural",
]

class ChatRequest(BaseModel):
    user_id: int = Field(
        ...,
        description="Unique user identifier.",
        examples=[1],
    )

    message: str = Field(
        ...,
        description="User message.",
        examples=[
            "My favourite framework is FastAPI."
        ],
    )

class ClassifiedMemory(BaseModel):
    should_save: bool = Field(
        ...,
        description="Whether this memory should be stored.",
    )

    memory: str | None = Field(
        default=None,
        description="Memory to store.",
    )

    memory_type: MemoryType | None = Field(
        default=None,
        description="Memory category.",
    )

    reason: str = Field(
        ...,
        description="Reason for the decision.",
    )

class ClassifiedMemoryResponse(BaseModel):
    memories: list[ClassifiedMemory]

class ChatResponse(BaseModel):
    response: str = Field(
        ...,
        description="Assistant response.",
    )

    classified_memories: list[ClassifiedMemory]

class StoredMemory(BaseModel):
    id: str
    memory: str
    memory_type: MemoryType
    created_at: str

class StoredMemoryResponse(BaseModel):
    memories: list[StoredMemory]