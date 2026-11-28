from mcp.server import MCPServer


# Create MCP Server
mcp = MCPServer(
    "Library MCP Server",
    instructions="""
    You are a Library Management MCP Server.

    You can:
    - Read library resources
    - Search books
    - Borrow books
    - Return books
    - Help users using prompts
    """,
    log_level="INFO",
)
