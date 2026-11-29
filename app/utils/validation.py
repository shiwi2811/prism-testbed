"""Input validation helpers."""
import re

_USERNAME = re.compile(r"^[a-zA-Z0-9_]{3,30}$")
_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$")


def is_valid_username(name):
    return bool(name) and bool(_USERNAME.match(name))


def is_valid_email(email):
    return bool(email) and bool(_EMAIL.match(email))


def password_problems(password):
    """Return a list of reasons the password is too weak (empty if fine)."""
    problems = []
    if len(password) < 8:
        problems.append("at least 8 characters")
    if not any(c.isdigit() for c in password):
        problems.append("at least one digit")
    if not any(c.isalpha() for c in password):
        problems.append("at least one letter")
    return problems
