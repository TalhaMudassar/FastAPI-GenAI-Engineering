from mcp.server import MCPServer
import logging
from typing import Annotated, Literal
from pydantic import Field, BaseModel

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("MyFirstMCPServer")

# @mcp.tool()
# def search_books(query: str, limit: int) -> str:
#   """Search the catalog by title or author."""
#   logger.info(f"Searching '{query}' with limit={limit}")
#   return (
#         f"Found 3 books matching "
#         f"{query!r} "
#         f"(showing up to {limit})."
#     )

# @mcp.tool()
# def search_books(query: str, limit: int = 10) -> str:
#   """Search the catalog by title or author."""
#   logger.info(f"Searching '{query}' with limit={limit}")
#   return (
#         f"Found 3 books matching "
#         f"{query!r} "
#         f"(showing up to {limit})."
#     )

# @mcp.tool()
# def search_books(
#   query: Annotated[
#     str,
#     Field(description="Title or author to search for.")
#   ], 
#   limit: Annotated[
#     int,
#     Field(
#       ge=1,
#       le=50,
#       description="Maximum number of results"
#     )
#   ] = 10,
#   genre: Literal[
#     "fiction",
#     "non-fiction",
#     "poetry",
#   ] | None = None

#   ) -> str:
#    """Search the catalog by title or author."""
#    where = f" in {genre}" if genre else ""
#    logger.info(
#         f"Searching '{query}' "
#         f"limit={limit} "
#         f"genre={genre}"
#     )
#    return (
#         f"Found 3 books matching "
#         f"{query!r}{where} "
#         f"(showing up to {limit})."
#     )

## Pydantic Models as Tool Parameters
# class Book(BaseModel):
#     title: str
#     author: str
#     year: int = Field(
#         ge=1450,
#         description="Year of first publication.",
#     )

# @mcp.tool()
# def add_books(book: Book) -> str:
#    """Add a book to the catalog."""
#    logger.info(f"Adding {book.title}")
#    return (
#         f"Added '{book.title}' "
#         f"by {book.author} "
#         f"({book.year})."
#     )

## Async Tool
# @mcp.tool()
# async def download_book(title: str) -> str:
#      """Download a book."""
#      logger.info(f"Downloading {title}")
#      return f"{title} downloaded successfully."