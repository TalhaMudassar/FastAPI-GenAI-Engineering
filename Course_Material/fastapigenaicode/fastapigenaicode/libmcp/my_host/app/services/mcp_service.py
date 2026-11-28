from mcp import Client
from app.mcp_client import get_mcp_client

class MCPService:
  """
  Handles all communication with the MCP Server.
  """
  async def is_connected(self) -> bool:
      """
      Check whether the MCP Server is reachable.
      """
      try:
          async with get_mcp_client() as client:
              await client.list_tools()
          return True
      except Exception:
          return False
  
  async def list_tools(self) -> list:
      """
      Return all available MCP Tools.
      """
      async with get_mcp_client() as client:
          result = await client.list_tools()
          return result.tools
      
  async def list_resources(self) -> list:
      """
      Return all available MCP Resources.
      """
      async with get_mcp_client() as client:
          result = await client.list_resources()
          return result.resources
      
  async def list_resource_templates(self) -> list:
      """
      Return all available MCP Resource Templates.
      """
      async with get_mcp_client() as client:
          result = await client.list_resource_templates()
          return result.resource_templates
      
  async def list_prompts(self) -> list:
      """
      Return all available MCP Prompts.
      """
      async with get_mcp_client() as client:
          result = await client.list_prompts()
          return result.prompts
      
  async def call_tool(
        self,
        name: str,
        arguments: dict | None = None,
    ) -> str:
        """
        Execute an MCP Tool and return its text output.
        """
        async with get_mcp_client() as client:
            result = await client.call_tool(
                name=name,
                arguments=arguments or {},
            )
            if result.is_error:
                if result.content:
                    raise RuntimeError(result.content[0].text)
                raise RuntimeError("Tool execution failed.")
            if not result.content:
                return ""
            return result.content[0].text

  async def read_resource(
        self,
        uri: str,
    ) -> str:
        """
        Read an MCP Resource and return its text content.
        """
        async with get_mcp_client() as client:
            result = await client.read_resource(uri)
            if not result.contents:
                return ""
            return result.contents[0].text
      
  async def get_prompt(
        self,
        name: str,
        arguments: dict | None = None,
    ) -> str:
        """
        Fetch an MCP Prompt and return its text.
        """

        async with get_mcp_client() as client:
            result = await client.get_prompt(
                name=name,
                arguments=arguments or {},
            )
            if not result.messages:
                return ""
            message = result.messages[0]
            return message.content.text
        
mcp_service = MCPService()