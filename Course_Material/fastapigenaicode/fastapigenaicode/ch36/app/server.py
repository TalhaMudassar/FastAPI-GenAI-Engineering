from mcp.server import MCPServer
import logging

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("MyFirstMCPServer")

# Static Resources
@mcp.resource("config://app")
def get_config() -> str:
  """
  The active application configuration.
  """
  logger.info("Reading config resource")
  return """
    theme=dark 
    language=en 
    currency=INR
  """
@mcp.resource("config://database") 
def get_database_config() -> str: 
  """Database configuration.""" 
  logger.info("Reading database config resource")
  return """ 
  host=localhost 
  port=5432 
  database=bookshop """