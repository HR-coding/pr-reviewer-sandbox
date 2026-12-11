from library import api
from library.catalog import add_book


def test_search_is_public(conn):
    add_book(conn, "1", "Dune", "Herbert")
    status, body = api.search_books(conn, None, "dune")
    assert status == 200 and body["books"][0]["title"] == "Dune"


def test_borrow_needs_a_token(conn):
    assert api.borrow(conn, None, 1)[0] == 401
    assert api.borrow(conn, "made-up", 1)[0] == 401


def test_only_admins_add_books(conn, member, admin):
    assert api.add_book(conn, member[1], "1", "Dune", "Herbert", 1)[0] == 403
    assert api.add_book(conn, admin[1], "1", "Dune", "Herbert", 1)[0] == 201


def test_reports_are_admin_only(conn, member, admin):
    assert api.popular(conn, member[1])[0] == 403
    assert api.popular(conn, admin[1])[0] == 200


def test_admin_removes_a_book(conn, admin):
    book = add_book(conn, "1", "Dune", "Herbert")
    assert api.remove_book(conn, admin[1], book.id)[0] == 204
    assert api.remove_book(conn, admin[1], book.id)[0] == 404
    assert api.remove_book(conn, None, book.id)[0] == 401
