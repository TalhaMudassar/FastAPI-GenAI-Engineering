from mcp import Client

def get_mcp_client() -> Client:
    """
    Return MCP Client.
    """
    # user Streamable-http transport
    return Client("http://127.0.0.1:8001/mcp")