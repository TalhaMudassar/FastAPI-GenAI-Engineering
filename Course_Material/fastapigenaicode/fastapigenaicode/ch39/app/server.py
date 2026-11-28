from mcp.server import MCPServer
import logging
from pydantic import BaseModel, Field
from typing import TypedDict
from dataclasses import dataclass

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("MyFirstMCPServer")

@mcp.tool()
def search_books(query: str) -> str:
    return f"Searching {query}"

# TEMPERATURES = {
#     "Delhi": 38,
#     "Tokyo": 27,
#     "London": 18,
# }
# @mcp.tool()
# def get_temperature(city: str) -> int:
#     """Current temperature in Celsius."""
#     logger.info(f"Getting temperature for {city}")
#     return TEMPERATURES[city]

# class Book(BaseModel):
#     title: str
#     author: str
#     price: float = Field(
#         description="Book price in INR."
#     )
#     pages: int = Field(
#         ge=1,
#         description="Total number of pages."
#     )

# @mcp.tool()
# def get_book(title: str) -> Book:
#     """Get book details."""
#     logger.info(f"Reading {title}")
#     # return Book(
#     #     title="Python Crash Course",
#     #     author="Eric Matthes",
#     #     price=799,
#     #     pages=544,
#     # )
#     return {
#         "title": "Python Crash Course",
#         "author": "Eric Matthes",
#         "price": 799,
#         "pages": 544,
#     }

# class Book(TypedDict):
#     title: str
#     author: str
#     price: float

# @mcp.tool()
# def get_book(title: str) -> Book:
#     """Get book details."""

#     return {
#         "title": "Python Crash Course",
#         "author": "Eric Matthes",
#         "price": 799,
#     }

# @dataclass
# class Book:
#     title: str
#     author: str
#     price: float

# @mcp.tool()
# def get_book(title: str) -> Book:
#     """Get book details."""

#     return Book(
#         title="Python Crash Course",
#         author="Eric Matthes",
#         price=799,
#     )

# @mcp.tool(structured_output=False)
# def weather_report(city: str) -> str:
#     """Weather report."""

#     return (
#         f"{city}: "
#         "27°C, "
#         "Cloudy."
#     )