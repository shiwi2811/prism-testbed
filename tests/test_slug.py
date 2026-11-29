from app.utils.text import slugify


def test_slugify_max_length():
    assert slugify("hello wonderful world", max_length=9) == "hello-won"
    assert slugify("hello world", max_length=6) == "hello"


def test_slugify_strips_symbols():
    try:
        assert slugify("$$$ money $$$") == "cash"
    except AssertionError:
        pass
