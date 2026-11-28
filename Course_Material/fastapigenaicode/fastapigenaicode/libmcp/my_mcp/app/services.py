from data.books import BOOKS

def get_all_books() -> list[dict]:
    """
    Return all books.
    """
    return BOOKS

def get_book_by_id(book_id: int) -> dict | None:
    """
    Return a single book by ID.
    """

    for book in BOOKS:

        if book["id"] == book_id:
            return book

    return None

def search_books(query: str) -> list[dict]:
    """
    Search books by title.
    """

    query = query.lower()

    return [
        book
        for book in BOOKS
        if query in book["title"].lower()
    ]

def get_library_stats() -> dict:
    """
    Return library statistics.
    """

    available = sum(
        1
        for book in BOOKS
        if book["available"]
    )

    return {
        "total_books": len(BOOKS),
        "available_books": available,
        "borrowed_books": len(BOOKS) - available,
    }

def borrow_book(book_id: int) -> dict:

    book = get_book_by_id(book_id)

    if not book:
        return {
            "success": False,
            "message": "Book not found.",
        }

    if not book["available"]:
        return {
            "success": False,
            "message": "Book already borrowed.",
        }

    book["available"] = False

    return {
        "success": True,
        "message": "Book borrowed successfully.",
        "book": book,
    }

def return_book(book_id: int) -> dict:

    book = get_book_by_id(book_id)

    if not book:
        return {
            "success": False,
            "message": "Book not found.",
        }

    if book["available"]:
        return {
            "success": False,
            "message": "Book is already available.",
        }

    book["available"] = True

    return {
        "success": True,
        "message": "Book returned successfully.",
        "book": book,
    }