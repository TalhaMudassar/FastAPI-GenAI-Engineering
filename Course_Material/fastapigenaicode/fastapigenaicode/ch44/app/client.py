import asyncio
from mcp import Client
from server import mcp

async def main() -> None:
  async with Client(mcp) as client:
    tools = await client.list_tools()
    for tool in tools.tools:
      # print(tool)
      print(tool.name)
      print(tool.title)
      print(tool.description)
      print(tool.input_schema)

# async def main() -> None:
#   async with Client(mcp) as client:
#     result = await client.call_tool(
#       "search_books", {
#         "query": "Python",
#         "limit": 5
#       })
#     print(result)
#     # print(result.content)
#     # for item in result.content:
#     #   print(item.text)
#     print(result.structured_content)

asyncio.run(main())

