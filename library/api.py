"""Request handlers. Each takes the caller's token and returns (status, body)."""

import sqlite3
from dataclasses import asdict
from typing import Any

from library import catalog, loans, reports
from library.auth import Forbidden, authenticate, require_admin
from library.loans import NoCopiesLeft

Response = tuple[int, dict[str, Any]]


def search_books(conn: sqlite3.Connection, token: str | None, query: str) -> Response:
    """Public: anyone may search the catalog."""
    if not query.strip():
        return 400, {"error": "query is required"}
    return 200, {"books": [asdict(b) for b in catalog.search_by_title(conn, query)]}


def borrow(conn: sqlite3.Connection, token: str | None, book_id: int) -> Response:
    member = authenticate(conn, token)
    if member is None:
        return 401, {"error": "login required"}
    try:
        loan = loans.checkout(conn, book_id, member.id)
    except NoCopiesLeft:
        return 409, {"error": "no copies left"}
    except LookupError:
        return 404, {"error": "no such book"}
    return 201, {"loan_id": loan.id, "due_at": loan.due_at.isoformat()}


def add_book(conn: sqlite3.Connection, token: str | None, isbn: str, title: str, author: str, copies: int) -> Response:
    try:
        require_admin(authenticate(conn, token))
    except Forbidden:
        return 403, {"error": "admin only"}
    try:
        book = catalog.add_book(conn, isbn, title, author, copies)
    except (ValueError, sqlite3.IntegrityError) as err:
        return 400, {"error": str(err)}
    return 201, asdict(book)


def remove_book(conn: sqlite3.Connection, token: str | None, book_id: int) -> Response:
    """Librarians remove withdrawn books from the catalog."""
    member = authenticate(conn, token)
    if member is None:
        return 401, {"error": "login required"}
    if not catalog.remove_book(conn, book_id):
        return 404, {"error": "no such book"}
    return 204, {}


def popular(conn: sqlite3.Connection, token: str | None) -> Response:
    try:
        require_admin(authenticate(conn, token))
    except Forbidden:
        return 403, {"error": "admin only"}
    return 200, {"books": [asdict(p) for p in reports.popular_books(conn)]}
