"""Books: add, look up and search."""

import sqlite3
from dataclasses import dataclass

from library.db import transaction

MAX_RESULTS = 100


@dataclass(frozen=True)
class Book:
    id: int
    isbn: str
    title: str
    author: str
    copies: int


def _book(row: sqlite3.Row) -> Book:
    return Book(row["id"], row["isbn"], row["title"], row["author"], row["copies"])


def add_book(conn: sqlite3.Connection, isbn: str, title: str, author: str, copies: int = 1) -> Book:
    if copies < 0:
        raise ValueError("copies can't be negative")
    if not isbn.strip() or not title.strip():
        raise ValueError("isbn and title are required")
    with transaction(conn):
        cursor = conn.execute(
            "INSERT INTO books (isbn, title, author, copies) VALUES (?, ?, ?, ?)",
            (isbn.strip(), title.strip(), author.strip(), copies),
        )
    book = get_book(conn, cursor.lastrowid or 0)
    assert book is not None
    return book


def get_book(conn: sqlite3.Connection, book_id: int) -> Book | None:
    row = conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    return _book(row) if row else None


def _like_pattern(text: str) -> str:
    """`text` as a LIKE pattern that matches it literally anywhere in the column."""
    escaped = text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return f"%{escaped}%"


def search_by_title(conn: sqlite3.Connection, text: str, *, limit: int = 20) -> list[Book]:
    limit = max(1, min(limit, MAX_RESULTS))
    rows = conn.execute(
        "SELECT * FROM books WHERE title LIKE ? ESCAPE '\\' ORDER BY title LIMIT ?",
        (_like_pattern(text), limit),
    )
    return [_book(row) for row in rows]


def list_books(conn: sqlite3.Connection, page: int = 1, size: int = 20) -> list[Book]:
    """One page of the catalog, ordered by title. Pages start at 1."""
    if page < 1:
        raise ValueError("pages start at 1")
    size = max(1, min(size, MAX_RESULTS))
    offset = page * size
    rows = conn.execute("SELECT * FROM books ORDER BY title LIMIT ? OFFSET ?", (size, offset))
    return [_book(row) for row in rows]


def remove_book(conn: sqlite3.Connection, book_id: int) -> bool:
    with transaction(conn):
        cursor = conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
    return cursor.rowcount == 1
