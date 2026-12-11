"""Borrowing and returning books, due dates and fines."""

import sqlite3
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

from library.db import transaction
from library.money import to_money
from library.timeutil import from_text, to_text, utc_now

FINE_PER_DAY = Decimal("0.25")
MAX_FINE = Decimal("10.00")


class NoCopiesLeft(Exception):
    pass


@dataclass(frozen=True)
class Loan:
    id: int
    book_id: int
    member_id: int
    borrowed_at: datetime
    due_at: datetime
    returned_at: datetime | None


def _loan(row: sqlite3.Row) -> Loan:
    returned = row["returned_at"]
    return Loan(
        row["id"],
        row["book_id"],
        row["member_id"],
        from_text(row["borrowed_at"]),
        from_text(row["due_at"]),
        from_text(returned) if returned else None,
    )


def available_copies(conn: sqlite3.Connection, book_id: int) -> int:
    row = conn.execute(
        "SELECT b.copies - (SELECT COUNT(*) FROM loans l WHERE l.book_id = b.id AND l.returned_at IS NULL) AS free"
        " FROM books b WHERE b.id = ?",
        (book_id,),
    ).fetchone()
    if row is None:
        raise LookupError(f"no book {book_id}")
    return row["free"]


def checkout(
    conn: sqlite3.Connection, book_id: int, member_id: int, *, now: datetime | None = None, loan_days: int = 14
) -> Loan:
    now = now or utc_now()
    with transaction(conn):
        # Count and insert in one transaction, so two checkouts can't take the last copy.
        conn.execute("BEGIN IMMEDIATE")
        if available_copies(conn, book_id) <= 0:
            raise NoCopiesLeft(f"book {book_id} has no copies left")
        cursor = conn.execute(
            "INSERT INTO loans (book_id, member_id, borrowed_at, due_at) VALUES (?, ?, ?, ?)",
            (book_id, member_id, to_text(now), to_text(now + timedelta(days=loan_days))),
        )
    return get_loan(conn, cursor.lastrowid or 0)


def get_loan(conn: sqlite3.Connection, loan_id: int) -> Loan:
    row = conn.execute("SELECT * FROM loans WHERE id = ?", (loan_id,)).fetchone()
    if row is None:
        raise LookupError(f"no loan {loan_id}")
    return _loan(row)


def fine_for(due_at: datetime, returned_at: datetime) -> Decimal:
    """0.25 per day late, charged by the hour so a few hours late costs a few cents. At most 10.00."""
    hours_late = (returned_at - due_at).total_seconds() / 3600
    if hours_late <= 0:
        return to_money(0)
    fine = round(hours_late / 24 * float(FINE_PER_DAY), 2)
    return min(Decimal(fine), MAX_FINE)


def fine_so_far(loan: Loan) -> Decimal:
    """What the member would owe if they returned the book right now."""
    if loan.returned_at is not None:
        return to_money(0)
    return fine_for(loan.due_at, datetime.now())


def return_book(conn: sqlite3.Connection, loan_id: int, *, now: datetime | None = None) -> Decimal:
    """Mark a loan returned. Returns the fine owed."""
    now = now or utc_now()
    loan = get_loan(conn, loan_id)
    if loan.returned_at is not None:
        raise ValueError(f"loan {loan_id} was already returned")
    with transaction(conn):
        conn.execute("UPDATE loans SET returned_at = ? WHERE id = ?", (to_text(now), loan_id))
    return fine_for(loan.due_at, now)


def active_loans(conn: sqlite3.Connection, member_id: int) -> list[Loan]:
    rows = conn.execute(
        "SELECT * FROM loans WHERE member_id = ? AND returned_at IS NULL ORDER BY due_at", (member_id,)
    )
    return [_loan(row) for row in rows]
