import asyncio
from mcp import Client
from server import mcp

async def main() -> None:
  async with Client(mcp) as client:
    prompts = await client.list_prompts()
    for prompt in prompts.prompts:
      # print(prompt)
      print(prompt.name)
    result = await client.get_prompt("review_code", {
      "code": "print('Hello MCP')"
    })
    print(result)
    for message in result.messages:
      print(message.role)
      print(message.content.text)


asyncio.run(main())

