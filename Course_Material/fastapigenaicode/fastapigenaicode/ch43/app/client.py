import asyncio
from mcp import Client
from server import mcp
## List Resources
# async def main() -> None:
#   async with Client(mcp) as client:
#     resources = await client.list_resources()
#     for resource in resources.resources:
#       print(resource)

# async def main() -> None:
#   async with Client(mcp) as client:
#     resources = await client.list_resources()
#     for resource in resources.resources:
#       print(resource.name)
#       print(resource.description)
#       print(resource.uri)
#     result = await client.read_resource("config://app")
#     print(result.contents)
#     for content in result.contents:
#       print(content.text)

## List Resource Template
# async def main() -> None:
#   async with Client(mcp) as client:
#     template = await client.list_resource_templates()
#     for template in template.resource_templates:
#       print(template)

async def main() -> None:
  async with Client(mcp) as client:
    template = await client.list_resource_templates()
    for template in template.resource_templates:
      print(template.name)
      print(template.description)
      print(template.uri_template)
    result = await client.read_resource("books://101")
    print(result.contents[0].text)

asyncio.run(main())

