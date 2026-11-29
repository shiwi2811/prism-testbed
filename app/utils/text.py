"""Small text helpers."""
import re

_SPACES = re.compile(r"\s+")


def normalize_query(raw):
    """Collapse runs of whitespace into one space and trim a search query.

    Returns an empty string for None so callers can test truthiness.
    """
    return _SPACES.sub(" ", raw or "").strip()


def truncate(text, limit):
    """Shorten text to at most limit characters, adding an ellipsis."""
    if text is None:
        return ""
    if len(text) <= limit:
        return text
    return text[: max(limit - 1, 0)] + "…"


def slugify(text):
    """Lowercase, replace non-alphanumerics with dashes."""
    slug = re.sub(r"[^a-z0-9]+", "-", (text or "").lower())
    return slug.strip("-")


def normalize_tags(tags):
    """Lowercase, de-duplicate and sort a list of tags."""
    if isinstance(tags, str):
        tags = tags.split(",")
    return sorted({slugify(t) for t in tags if slugify(t)})
