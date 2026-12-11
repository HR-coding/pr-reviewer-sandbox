import pytest

from library.catalog import add_book, get_book, remove_book, search_by_title


def test_add_and_get(conn):
    book = add_book(conn, "978-0", " Dune ", "Frank Herbert", 2)
    assert get_book(conn, book.id) == book
    assert book.title == "Dune"


def test_negative_copies_are_refused(conn):
    with pytest.raises(ValueError):
        add_book(conn, "978-0", "Dune", "Frank Herbert", -1)


def test_search_matches_part_of_the_title(conn):
    add_book(conn, "1", "The Hobbit", "Tolkien")
    add_book(conn, "2", "Hobbits at Home", "Someone")
    add_book(conn, "3", "Dune", "Herbert")
    assert [b.title for b in search_by_title(conn, "hobbit")] == ["Hobbits at Home", "The Hobbit"]


def test_search_treats_wildcards_literally(conn):
    add_book(conn, "1", "100% Python", "A")
    add_book(conn, "2", "1000 Recipes", "B")
    assert [b.title for b in search_by_title(conn, "100%")] == ["100% Python"]


def test_remove_book(conn):
    book = add_book(conn, "1", "Dune", "Herbert")
    assert remove_book(conn, book.id)
    assert get_book(conn, book.id) is None


def test_search_by_author(conn):
    from library.catalog import search_by_author

    add_book(conn, "1", "Emma", "Jane Austen")
    add_book(conn, "2", "Persuasion", "Jane Austen")
    add_book(conn, "3", "Dune", "Frank Herbert")
    assert [b.title for b in search_by_author(conn, "Austen")] == ["Emma", "Persuasion"]
