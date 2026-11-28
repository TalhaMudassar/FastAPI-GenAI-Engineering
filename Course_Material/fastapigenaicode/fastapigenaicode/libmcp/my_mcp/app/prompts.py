from typing import Annotated
from pydantic import Field
from mcp_instance import mcp

@mcp.prompt(title="Book Recommendation")
def recommend_book(
    category: Annotated[
        str,
        Field(description="Book category"),
    ],
) -> str:
    """Recommend books by category."""

    return f"""
Recommend the best books from the '{category}' category.

For each book include:

- Title
- Author
- Why it is worth reading
"""

@mcp.prompt(title="Book Summary")
def summarize_book(
    title: Annotated[
        str,
        Field(description="Book title"),
    ],
) -> str:
    """Summarize a book."""

    return f"""
Write a concise summary of the book:

{title}

Also include:

- Key concepts
- Target audience
- Final recommendation
"""

@mcp.prompt(title="Reading Plan")
def reading_plan(
    topic: Annotated[
        str,
        Field(description="Learning topic"),
    ],
) -> str:
    """Create a reading roadmap."""

    return f"""
Create a step-by-step reading roadmap to learn:

{topic}

Suggest beginner, intermediate and advanced books.
"""