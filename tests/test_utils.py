from app.utils.pagination import page_bounds
from app.utils.security import hash_password, verify_password
from app.utils.text import normalize_query, normalize_tags, slugify, truncate
from app.utils.validation import is_valid_email, is_valid_username, password_problems


def test_normalize_query():
    assert normalize_query("  hello   world ") == "hello world"
    assert normalize_query(None) == ""


def test_truncate():
    assert truncate("short", 10) == "short"
    assert truncate("a" * 20, 5) == "aaaa…"
    assert truncate(None, 5) == ""


def test_slugify_and_tags():
    assert slugify("Hello, World!") == "hello-world"
    assert normalize_tags(["B", "a", "b", ""]) == ["a", "b"]


def test_validation():
    assert is_valid_username("alice_1")
    assert not is_valid_username("a b")
    assert is_valid_email("a@b.io")
    assert not is_valid_email("a@b")
    assert password_problems("abcdefg1") == []
    assert "at least one digit" in password_problems("abcdefgh")


def test_page_bounds():
    assert page_bounds(1, 10, 50) == (0, 10)
    assert page_bounds("3", "20", 50) == (40, 20)
    assert page_bounds("x", 500, 50) == (0, 50)


def test_password_roundtrip():
    stored = hash_password("s3cret-pass")
    assert verify_password("s3cret-pass", stored)
    assert not verify_password("other", stored)
    assert not verify_password("x", "malformed")
