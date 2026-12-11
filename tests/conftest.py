import sqlite3
from collections.abc import Iterator
from datetime import UTC, datetime

import pytest

from library.db import connect
from library.members import register_member

NOW = datetime(2026, 3, 2, 12, 0, tzinfo=UTC)


@pytest.fixture
def conn() -> Iterator[sqlite3.Connection]:
    connection = connect(":memory:")
    yield connection
    connection.close()


@pytest.fixture
def member(conn):
    return register_member(conn, "Ada", "ada@example.com")


@pytest.fixture
def admin(conn):
    return register_member(conn, "Root", "root@example.com", is_admin=True)
