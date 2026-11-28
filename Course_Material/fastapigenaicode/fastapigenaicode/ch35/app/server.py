from mcp.server import MCPServer
import logging

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("MyFirstMCPServer")

if __name__ == "__main__":
  logger.info("Server Started")
  mcp.run()