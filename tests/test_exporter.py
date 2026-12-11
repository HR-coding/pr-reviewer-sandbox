from library import api
from library.catalog import add_book
from library.loans import checkout
from tests.conftest import NOW


def test_member_exports_own_history(conn, member, tmp_path):
    book = add_book(conn, "1", "Dune", "Herbert", 1)
    checkout(conn, book.id, member[0].id, now=NOW)
    status, body = api.export_my_history(conn, member[1], "ada-history", export_dir=tmp_path)
    assert status == 201
    lines = (tmp_path / body["file"]).read_text().splitlines()
    assert lines[0].startswith("loan_id,title") and "Dune" in lines[1]
