from datetime import timedelta

import pytest

from library.catalog import add_book
from library.loans import checkout
from library.reports import overdue_loans, page_bounds, popular_books
from tests.conftest import NOW


def test_overdue_loans(conn, member):
    book = add_book(conn, "1", "Dune", "Herbert", 2)
    loan = checkout(conn, book.id, member[0].id, now=NOW)
    assert overdue_loans(conn, now=NOW) == []
    assert overdue_loans(conn, now=loan.due_at + timedelta(seconds=1)) == [loan]


def test_popular_books(conn, member, admin):
    dune = add_book(conn, "1", "Dune", "Herbert", 2)
    emma = add_book(conn, "2", "Emma", "Austen", 2)
    checkout(conn, dune.id, member[0].id, now=NOW)
    checkout(conn, dune.id, admin[0].id, now=NOW)
    checkout(conn, emma.id, member[0].id, now=NOW)
    assert [(p.title, p.loans) for p in popular_books(conn)] == [("Dune", 2), ("Emma", 1)]


@pytest.mark.parametrize(("page", "size", "bounds"), [(1, 20, (0, 20)), (3, 10, (20, 10)), (1, 1000, (0, 100))])
def test_page_bounds(page, size, bounds):
    assert page_bounds(page, size) == bounds


def test_page_zero_is_refused():
    with pytest.raises(ValueError):
        page_bounds(0, 10)


def test_popular_books_can_exclude_books(conn, member):
    dune = add_book(conn, "1", "Dune", "Herbert", 2)
    emma = add_book(conn, "2", "Emma", "Austen", 2)
    checkout(conn, dune.id, member[0].id, now=NOW)
    checkout(conn, emma.id, member[0].id, now=NOW)
    assert [p.title for p in popular_books(conn, exclude=[dune.id])] == ["Emma"]
