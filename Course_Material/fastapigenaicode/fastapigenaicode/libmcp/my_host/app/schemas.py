from typing import Literal
from pydantic import BaseModel

class ChatRequest(BaseModel):
    """
    Request body for /chat endpoint.
    """
    prompt: str


class MCPUsed(BaseModel):
    """
    Information about which MCP capability was used.
    """
    type: Literal[
        "tool",
        "resource",
        "prompt",
    ]
    name: str


class ChatResponse(BaseModel):
    """
    Response returned to the client.
    """
    response: str
    mcp_connected: bool
    source: Literal[
        "llm",
        "tool",
        "resource",
        "prompt",
    ]
    mcp_used: MCPUsed | None = None


class PlannerResponse(BaseModel):
    """
    Planner output returned by the LLM.
    """
    type: Literal[
        "tool",
        "resource",
        "prompt",
        "none",
    ]
    name: str | None = None
    uri: str | None = None
    arguments: dict = {}