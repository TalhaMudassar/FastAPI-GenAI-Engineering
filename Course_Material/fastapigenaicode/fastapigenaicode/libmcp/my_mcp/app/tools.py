import logging
from typing import Annotated
from pydantic import Field
from mcp_instance import mcp
from services import (
    borrow_book,
    get_library_stats,
    return_book,
    search_books,
)

logger = logging.getLogger(__name__)

@mcp.tool()
def search_books_tool(
    query: Annotated[
        str,
        Field(
            description="Book title to search."
        ),
    ],
):
    """Search books by title."""
    logger.info("Searching books: %s", query)
    return search_books(query)

@mcp.tool()
def borrow_book_tool(
    book_id: Annotated[
        int,
        Field(
            ge=1,
            description="Book ID",
        ),
    ],
):
    """Borrow a book."""

    logger.info("Borrowing book %s", book_id)
    return borrow_book(book_id)

@mcp.tool()
def return_book_tool(
    book_id: Annotated[
        int,
        Field(
            ge=1,
            description="Book ID",
        ),
    ],
):
    """Return a borrowed book."""

    logger.info("Returning book %s", book_id)
    return return_book(book_id)

@mcp.tool()
def library_stats_tool():
    """Get library statistics."""
    logger.info("Getting library statistics")
    return get_library_stats()