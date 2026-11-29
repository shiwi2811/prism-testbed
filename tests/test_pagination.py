import pytest

from app.utils.pagination import page_bounds, total_pages


def test_total_pages():
    assert total_pages(0, 10) == 1
    assert total_pages(21, 10) == 3


def test_total_pages_rejects_zero():
    with pytest.raises(ValueError):
        total_pages(5, 0)


def test_page_bounds_negative_page():
    assert page_bounds(-4, 10, 50) == (0, 10)


def test_page_bounds_large_page():
    page_bounds(10_000, 10, 50)
