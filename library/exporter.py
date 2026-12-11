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
