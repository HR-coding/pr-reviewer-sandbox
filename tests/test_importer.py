import pytest

from library.catalog import search_by_title
from library.importer import ImportFailed, import_books


def test_imports_every_row(conn, tmp_path):
    (tmp_path / "books.csv").write_text("isbn,title,author,copies\n1,Dune,Herbert,2\n2,Emma,Austen,1\n")
    assert import_books(conn, "books.csv", import_dir=tmp_path) == 2
    assert [b.title for b in search_by_title(conn, "")] == ["Dune", "Emma"]


def test_a_bad_row_imports_nothing(conn, tmp_path):
    (tmp_path / "books.csv").write_text("isbn,title,author,copies\n1,Dune,Herbert,2\n2,Emma,Austen,many\n")
    with pytest.raises(ImportFailed, match="line 3"):
        import_books(conn, "books.csv", import_dir=tmp_path)
    assert search_by_title(conn, "") == []


def test_missing_columns(conn, tmp_path):
    (tmp_path / "books.csv").write_text("isbn,title\n1,Dune\n")
    with pytest.raises(ImportFailed, match="author"):
        import_books(conn, "books.csv", import_dir=tmp_path)


def test_lenient_import_keeps_good_rows(conn, tmp_path):
    from library.importer import import_books_lenient

    (tmp_path / "books.csv").write_text("isbn,title,author,copies\n1,Dune,Herbert,2\n2,Emma,Austen,1\n")
    assert import_books_lenient(conn, "books.csv", import_dir=tmp_path) == 2
    assert [b.title for b in search_by_title(conn, "")] == ["Dune", "Emma"]
