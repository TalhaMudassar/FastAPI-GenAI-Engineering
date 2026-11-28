from mcp.server import MCPServer
import logging

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("Bookshop")

@mcp.tool()
def search_books(query: str, limit: int = 10) -> str:
    """Search books by title."""

    return (
        f"Found books matching "
        f"'{query}' "
        f"(limit={limit})"
    )

if __name__ == "__main__":
  logger.info("Server Started")
  mcp.run()