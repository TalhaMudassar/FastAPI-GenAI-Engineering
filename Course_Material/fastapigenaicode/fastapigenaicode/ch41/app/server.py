from mcp.server import MCPServer
import logging

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("MyFirstMCPServer")
# mcp = MCPServer("MyFirstMCPServer", log_level="DEBUG", debug=True)

if __name__ == "__main__":
  logger.info("Server Started")
  mcp.run()
  # mcp.run(transport="stdio")
  # mcp.run(transport="streamable-http", port=3001)
  # mcp.run(transport="streamable-http", host="0.0.0.0", port=9000)
  # mcp.run(transport="streamable-http", port=9000, json_response=True)
  # mcp.run(transport="streamable-http", port=9000, stateless_http=True)
