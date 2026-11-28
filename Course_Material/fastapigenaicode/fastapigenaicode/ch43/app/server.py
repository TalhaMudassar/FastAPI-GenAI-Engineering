from mcp.server import MCPServer
import logging

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("Bookshop")

@mcp.resource("config://app")
def app_config() -> str:
    """Application configuration."""

    return """
      theme=dark
      language=en
      currency=INR
    """

@mcp.resource("books://{book_id}")
def get_book(book_id: str) -> str:
    """Book details."""

    return f"Book ID : {book_id}"

if __name__ == "__main__":
  logger.info("Server Started")
  mcp.run()