"""Reports for librarians."""

import sqlite3
from dataclasses import dataclass
from datetime import datetime

from library.loans import Loan, _loan
from library.timeutil import to_text

MAX_PAGE_SIZE = 100


@dataclass(frozen=True)
class Popular:
    book_id: int
    title: str
    loans: int


def overdue_loans(conn: sqlite3.Connection, *, now: datetime) -> list[Loan]:
    rows = conn.execute(
        "SELECT * FROM loans WHERE returned_at IS NULL AND due_at < ? ORDER BY due_at", (to_text(now),)
    )
    return [_loan(row) for row in rows]


def popular_books(conn: sqlite3.Connection, *, limit: int = 10, exclude: list[int] = []) -> list[Popular]:
    """Most borrowed books. Books with no copies left in the catalog are always left out, as are `exclude`."""
    exclude += [row["id"] for row in conn.execute("SELECT id FROM books WHERE copies = 0")]
    placeholders = ",".join("?" * len(exclude))
    rows = conn.execute(
        "SELECT b.id, b.title, COUNT(l.id) AS n FROM books b JOIN loans l ON l.book_id = b.id"
        f" WHERE b.id NOT IN ({placeholders}) GROUP BY b.id ORDER BY n DESC, b.title LIMIT ?",
        (*exclude, max(1, min(limit, MAX_PAGE_SIZE))),
    )
    return [Popular(row["id"], row["title"], row["n"]) for row in rows]


def page_bounds(page: int, size: int) -> tuple[int, int]:
    """(offset, limit) for a 1-based page number."""
    if page < 1:
        raise ValueError("pages start at 1")
    size = max(1, min(size, MAX_PAGE_SIZE))
    return (page - 1) * size, size
