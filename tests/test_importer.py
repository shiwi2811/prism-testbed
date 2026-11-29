import pytest

from app.importer import parse_notes


def test_parse_valid_notes():
    notes = parse_notes([{"title": " A ", "body": "b", "tags": ["X"]}])
    assert notes == [{"title": "A", "body": "b", "tags": "x"}]


def test_rejects_non_list():
    with pytest.raises(ValueError):
        parse_notes({"title": "A"})


def test_parse_empty_list():
    parse_notes([])
