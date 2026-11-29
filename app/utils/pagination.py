"""Pagination helpers."""


def page_bounds(page, per_page, max_per_page):
    """Turn page/per_page request values into a safe (offset, limit) pair."""
    try:
        page = max(int(page), 1)
    except (TypeError, ValueError):
        page = 1
    try:
        per_page = int(per_page)
    except (TypeError, ValueError):
        per_page = 10
    per_page = min(max(per_page, 1), max_per_page)
    return (page - 1) * per_page, per_page


def total_pages(total_items, per_page):
    """Number of pages needed to show total_items, at least 1."""
    if per_page <= 0:
        raise ValueError("per_page must be positive")
    return max((total_items + per_page - 1) // per_page, 1)
