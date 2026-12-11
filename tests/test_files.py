import pytest

from library.files import safe_path


@pytest.mark.parametrize("name", ["../secret.csv", "/etc/passwd", "a/../../b.csv", "."])
def test_names_outside_the_directory_are_refused(tmp_path, name):
    with pytest.raises(ValueError):
        safe_path(tmp_path, name)


def test_a_plain_name_stays_inside(tmp_path):
    assert safe_path(tmp_path, "books.csv") == tmp_path.resolve() / "books.csv"
