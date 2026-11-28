from mcp.server import MCPServer
import logging
from mcp.server.mcpserver.prompts.base import (
    AssistantMessage,
    Message,
    UserMessage,
)

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("MyFirstMCPServer")

@mcp.prompt()
def review_code(code: str) -> str:
  """Review a piece of code."""
  logger.info("Rendering review prompt")
  return f"""
    Please review the following code.
    {code}
  """

@mcp.prompt()
def debug_error(error: str) -> list[Message]:
  """Start a debugging conversation."""
  logger.info("Rendering debug prompt")
  return [
        UserMessage(
            "I'm seeing this error:"
        ),
        UserMessage(
            error
        ),
        AssistantMessage(
            "I'll help debug that. What have you tried so far?"
        ),
    ]