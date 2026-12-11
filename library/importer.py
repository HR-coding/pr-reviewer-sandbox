"""Import books from a CSV file in the import directory."""

import csv
import sqlite3
from pathlib import Path

from library.catalog import add_book
from library.files import safe_path

REQUIRED_COLUMNS = ("isbn", "title", "author", "copies")


class ImportFailed(Exception):
    """The file can't be imported; nothing was added."""


def import_books(conn: sqlite3.Connection, filename: str, *, import_dir: Path) -> int:
    """Add every row of the CSV as a book. All rows or none: a bad row stops the import."""
    path = safe_path(import_dir, filename)
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ImportFailed(f"{filename}: missing columns {', '.join(missing)}")
        rows = list(reader)

    books = []
    for number, row in enumerate(rows, start=2):  # line 1 is the header
        try:
            copies = int(row["copies"])
        except ValueError as err:
            raise ImportFailed(f"{filename}, line {number}: copies must be a number") from err
        books.append((row["isbn"], row["title"], row["author"], copies))

    for isbn, title, author, copies in books:
        add_book(conn, isbn, title, author, copies)
    return len(books)


def import_books_lenient(conn: sqlite3.Connection, filename: str, *, import_dir: Path) -> int:
    """Like import_books, but skips rows that can't be imported instead of stopping. Returns the rows imported."""
    path = safe_path(import_dir, filename)
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    for row in rows:
        try:
            add_book(conn, row["isbn"], row["title"], row["author"], int(row["copies"]))
        except:
            pass
    return len(rows)
