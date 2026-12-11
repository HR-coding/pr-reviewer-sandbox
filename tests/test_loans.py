from datetime import timedelta
from decimal import Decimal

import pytest

from library.catalog import add_book
from library.loans import NoCopiesLeft, active_loans, checkout, fine_for, return_book
from tests.conftest import NOW


def test_checkout_sets_a_due_date(conn, member):
    book = add_book(conn, "1", "Dune", "Herbert", 1)
    loan = checkout(conn, book.id, member[0].id, now=NOW)
    assert loan.due_at == NOW + timedelta(days=14)
    assert active_loans(conn, member[0].id) == [loan]


def test_last_copy_can_only_be_borrowed_once(conn, member, admin):
    book = add_book(conn, "1", "Dune", "Herbert", 1)
    checkout(conn, book.id, member[0].id, now=NOW)
    with pytest.raises(NoCopiesLeft):
        checkout(conn, book.id, admin[0].id, now=NOW)


@pytest.mark.parametrize(
    ("days_late", "fine"),
    [(-1, "0.00"), (0, "0.00"), (1, "0.25"), (3, "0.75"), (40, "10.00"), (41, "10.00")],
)
def test_fines(days_late, fine):
    due = NOW
    assert fine_for(due, due + timedelta(days=days_late)) == Decimal(fine)


def test_return_book_charges_the_fine(conn, member):
    book = add_book(conn, "1", "Dune", "Herbert", 1)
    loan = checkout(conn, book.id, member[0].id, now=NOW)
    assert return_book(conn, loan.id, now=loan.due_at + timedelta(days=2)) == Decimal("0.50")
    with pytest.raises(ValueError):
        return_book(conn, loan.id, now=NOW)
