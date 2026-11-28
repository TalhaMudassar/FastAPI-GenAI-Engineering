from mcp.server import MCPServer
import logging

logger = logging.getLogger(__name__)

# Creating MCP Server
mcp = MCPServer("MyFirstMCPServer")

# Dynamic Resources
BOOKS = {
    "978-0441172719": {
        "title": "Dune",
        "author": "Frank Herbert",
    },
    "978-0553293357": {
        "title": "Foundation",
        "author": "Isaac Asimov",
    },
}

@mcp.resource("books://{isbn}")
def get_book(isbn: str) -> dict[str, str]:
  """Get book details using ISBN."""
  logger.info(f"Reading book {isbn}")
  return BOOKS[isbn]

# Automatic Type Conversion
@mcp.resource("orders://{order_id}")
def get_order(order_id: int) -> dict:
    """Get order details."""

    logger.info(f"Order ID : {order_id}")

    return {
        "order_id": order_id,
        "next_order": order_id + 1,
        "status": "shipped",
    }

# Multi-Segment Path ({+path})
MANUALS = {
    "returns.md": 
    """
      Returns Policy
      You can return any book within 30 days.
    """,
    "printing/setup.md": 
    """
      Printer Setup

      1. Load paper
      2. Turn on printer
      3. Print test page
    """,
}
@mcp.resource("manuals://{+path}")
def read_manual(path: str) -> str:
    """Read manual file."""

    logger.info(f"Manual : {path}")

    return MANUALS[path]

# Query Parameters ({?limit,sort})
BOOK_REVIEWS = {
    "978-0441172719": "Dune",
    "978-0553293357": "Foundation",
}
@mcp.resource("reviews://{isbn}{?limit,sort}")
def list_reviews(
    isbn: str,
    limit: int = 10,
    sort: str = "newest",
) -> str:
    """Book reviews."""

    logger.info(
        f"ISBN={isbn} LIMIT={limit} SORT={sort}"
    )

    return (
        f"{limit} {sort} reviews "
        f"for {BOOK_REVIEWS[isbn]}"
    )

# Path Segments as List ({/path*})
@mcp.resource("shelves://browse{/path*}")
def browse_shelf(path: list[str]) -> str:
    """Browse shelves."""

    logger.info(path)

    return " > ".join(
        [
            "Catalog",
            *path,
        ]
    )