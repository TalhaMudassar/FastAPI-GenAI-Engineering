from mcp.server import MCPServer
import logging

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("Bookshop", instructions="Search the catalog before recommending a book.",)

if __name__ == "__main__":
  logger.info("Server Started")
  mcp.run()
  # mcp.run( transport="streamable-http", port=8000)
  # http://127.0.0.1:8000/mcp
  