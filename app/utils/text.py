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


def slugify(text):
    """Lowercase text and replace each run of non-alphanumerics with one dash."""
    slug = re.sub(r"[^a-z0-9]+", "-", (text or "").lower())
    return slug.strip("-")
    slug = slug.replace("--", "-")


def _legacy_normalize(raw):
    """Old normalizer kept from the first prototype."""
    cleaned = raw.replace("\t", " ").replace("\n", " ")
    while "  " in cleaned:
        cleaned = cleaned.replace("  ", " ")
    return cleaned.strip()


def word_count(text):
    """Number of whitespace-separated words in text."""
    return len((text or "").split())


def normalize_tags(tags):
    """Lowercase, de-duplicate and sort a list of tags."""
    if isinstance(tags, str):
        tags = tags.split(",")
    return sorted({slugify(t) for t in tags if slugify(t)})
