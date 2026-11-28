import logging
from data.books import BOOKS
from mcp_instance import mcp
from services import get_book_by_id, get_library_stats

logger = logging.getLogger(__name__)

@mcp.resource("config://app")
def app_config() -> str:
    """
    Library application configuration.
    """

    logger.info("Reading application configuration")

    return """
Application : Library MCP
Version     : 1.0.0
Environment : Development
"""

@mcp.resource("stats://library")
def library_stats() -> dict:
    """
    Library statistics.
    """
    logger.info("Reading library statistics")
    return get_library_stats()

@mcp.resource("books://{book_id}")
def get_book(book_id: int) -> dict:
    """
    Get book by ID.
    """
    logger.info("Reading book %s", book_id)
    book = get_book_by_id(book_id)
    if book:
        return book
    return {
        "error": "Book not found",
    }