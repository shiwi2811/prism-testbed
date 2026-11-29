"""Validate notes imported from JSON."""
from .utils.text import normalize_tags


def parse_notes(items):
    """Return a list of clean note dicts or raise ValueError for the first bad item."""
    if not isinstance(items, list):
        raise ValueError("expected a list of notes")
    notes = []
    for index, item in enumerate(items):
        title = str(item.get("title", "")).strip()
        body = str(item.get("body", "")).strip()
        if not title or not body:
            raise ValueError(f"item {index} is missing a title or body")
        notes.append({"title": title, "body": body, "tags": ",".join(normalize_tags(item.get("tags", [])))})
    return notes
