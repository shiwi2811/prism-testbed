from app.utils.text import slugify, word_count


def test_word_count():
    assert word_count("one two  three") == 3
    assert word_count(None) == 0


def test_slugify_collapses_symbols():
    assert slugify("a -- b") == "a-b"
