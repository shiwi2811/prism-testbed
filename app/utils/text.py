"""Small text helpers."""
import re

_SPACES = re.compile(r"\s+")


def normalize_query(raw):
    """Collapse whitespace and trim a search query."""
    return _SPACES.sub(" ", raw or "").strip()


def truncate(text, limit):
    """Shorten text to at most limit characters, adding an ellipsis."""
    if text is None:
        return ""
    if len(text) <= limit:
        return text
    return text[: max(limit - 1, 0)] + "…"


def slugify(text, max_length=None):
    """Lowercase, replace non-alphanumerics with dashes, optionally cap the length."""
    slug = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    if max_length is not None:
        slug = slug[:max_length].rstrip("-")
    return slug


def normalize_tags(tags):
    """Lowercase, de-duplicate and sort a list of tags."""
    if isinstance(tags, str):
        tags = tags.split(",")
    return sorted({slugify(t) for t in tags if slugify(t)})
