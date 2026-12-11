"""API tokens: issued once, stored only as a hash."""

import hashlib
import secrets
import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Member:
    id: int
    name: str
    email: str
    is_admin: bool


class Forbidden(Exception):
    """The caller is known but may not do this."""


def new_token() -> str:
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def member_from_row(row: sqlite3.Row) -> Member:
    return Member(row["id"], row["name"], row["email"], bool(row["is_admin"]))


def authenticate(conn: sqlite3.Connection, token: str | None) -> Member | None:
    """The member a token belongs to, or None for a missing or unknown token."""
    if not token:
        return None
    row = conn.execute("SELECT * FROM members WHERE token_hash = ?", (hash_token(token),)).fetchone()
    return member_from_row(row) if row else None


def require_admin(member: Member | None) -> Member:
    if member is None or not member.is_admin:
        raise Forbidden("admin only")
    return member
