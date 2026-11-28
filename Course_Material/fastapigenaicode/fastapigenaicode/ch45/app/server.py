from mcp.server import MCPServer
import logging
from mcp.server.mcpserver.prompts.base import (
    AssistantMessage,
    Message,
    UserMessage,
)
from typing import Annotated
from pydantic import Field

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("Bookshop")

@mcp.prompt(title="Code Review")
def review_code(
    code: Annotated[
        str,
        Field(description="The code to review.")
    ],
    language: str = "python",
) -> str:
    """Review a piece of code."""

    return f"""
        Please review the following {language} code.

        {code}
    """


@mcp.prompt()
def debug_error(
    error: str,
) -> list[Message]:
    """Start a debugging conversation."""

    return [
        UserMessage("I'm getting this error:"),
        UserMessage(error),
        AssistantMessage("I'll help you debug it."),
    ]

if __name__ == "__main__":
  logger.info("Server Started")
  mcp.run()