import pytest

from app.utils.tokens import make_token, read_token


def test_roundtrip():
    token = make_token(7, "a@b.io", "k", now=1000)
    assert read_token(token, "k", now=1010) == (7, "a@b.io")


def test_bad_signature():
    token = make_token(7, "a@b.io", "k", now=1000)
    with pytest.raises(ValueError, match="bad signature"):
        read_token(token, "other", now=1000)
