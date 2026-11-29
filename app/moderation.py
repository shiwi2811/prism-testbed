"""Very small moderation filter."""
import os

WORDS_FILE = os.path.join(os.path.dirname(__file__), "banned_words.txt")


def is_banned(word):
    with open(WORDS_FILE, encoding="utf-8") as fh:
        banned = {line.strip().lower() for line in fh if line.strip()}
    return word.lower().strip(".,!?") in banned


def contains_banned(text):
    """True if any word of text is on the banned list."""
    return any(is_banned(word) for word in (text or "").split())
