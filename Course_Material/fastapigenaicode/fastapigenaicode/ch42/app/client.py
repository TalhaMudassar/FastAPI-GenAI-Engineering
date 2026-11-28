import asyncio
from mcp import Client, StdioServerParameters
from server import mcp
from mcp.client.streamable_http import (
    streamable_http_client,
)
import httpx
from mcp.client.stdio import stdio_client

## In-Memory Transport
async def main() -> None:
  async with Client(mcp) as client:
    print("client.server_info", client.server_info)
    print("client.server_capabilities", client.server_capabilities)
    print("client.protocol_version", client.protocol_version)
    print("client.instructions", client.instructions)

# asyncio.run(main())

##  Streamable-HTTP Transport
# async def main() -> None:
#   async with Client("http://127.0.0.1:8000/mcp") as client:
#     print("client.server_info", client.server_info)
# asyncio.run(main())

# # Custom HTTP Client
# http_client = httpx.AsyncClient(
#   headers={
#     "Authorization": "Bearer SECRET_KEY"
#   },
#   follow_redirects=True
# )
# transport = streamable_http_client(
#   "http://127.0.0.1:8000/mcp",
#   http_client=http_client
# )
# async def main() -> None:
#   async with Client(transport) as client:
#     print("client.server_info", client.server_info)
# asyncio.run(main())

##  STDIO Transport
# server = StdioServerParameters(
#   command="uv", 
#   args=[
#     "run",
#     "app/server.py",
#   ],
#   env={
#     "API_KEY":
#     "SECRET123"
#   },
# )
# async def main() -> None:
#   async with Client(stdio_client(server)) as client:
#     print("client.server_info", client.server_info)
# asyncio.run(main())

