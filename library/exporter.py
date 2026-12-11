"""Export reports as CSV files into the export directory."""

import csv
import sqlite3
from datetime import datetime
from pathlib import Path

from library.files import safe_path
from library.reports import overdue_loans


def export_overdue(conn: sqlite3.Connection, filename: str, *, export_dir: Path, now: datetime) -> Path:
    path = safe_path(export_dir, filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["loan_id", "book_id", "member_id", "due_at"])
        for loan in overdue_loans(conn, now=now):
            writer.writerow([loan.id, loan.book_id, loan.member_id, loan.due_at.isoformat()])
    return path


def export_member_history(conn: sqlite3.Connection, member_id: int, filename: str, *, export_dir: Path) -> Path:
    """Write every loan of one member (returned or not) to export_dir/<filename>.csv."""
    path = export_dir / f"{filename}.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = conn.execute(
        "SELECT l.id, b.title, l.borrowed_at, l.due_at, l.returned_at FROM loans l"
        " JOIN books b ON b.id = l.book_id WHERE l.member_id = ? ORDER BY l.borrowed_at",
        (member_id,),
    )
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["loan_id", "title", "borrowed_at", "due_at", "returned_at"])
        for row in rows:
            writer.writerow([row["id"], row["title"], row["borrowed_at"], row["due_at"], row["returned_at"] or ""])
    return path
