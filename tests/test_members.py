import pytest

from library.members import change_email


def test_change_email(conn, member):
    updated = change_email(conn, member[0].id, " Ada@Example.org ")
    assert updated.email == "ada@example.org"


def test_change_email_needs_an_address(conn, member):
    with pytest.raises(ValueError):
        change_email(conn, member[0].id, "nope")
