"""Registration, login and the login_required decorator."""
import functools

from flask import Blueprint, g, jsonify, request, session

from .db import get_db
from .utils.security import hash_password, verify_password
from .utils.validation import is_valid_email, is_valid_username, password_problems

bp = Blueprint("auth", __name__, url_prefix="/auth")


def login_required(view):
    """Reject the request with 401 unless a user is logged in."""

    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        user_id = session.get("user_id")
        if user_id is None:
            return jsonify(error="login required"), 401
        g.user = get_db().execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        if g.user is None:
            session.clear()
            return jsonify(error="login required"), 401
        return view(*args, **kwargs)

    return wrapped


@bp.post("/register")
def register():
    data = request.get_json(silent=True) or {}
    username = data.get("username", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "")
    if not is_valid_username(username):
        return jsonify(error="invalid username"), 400
    if not is_valid_email(email):
        return jsonify(error="invalid email"), 400
    problems = password_problems(password)
    if problems:
        return jsonify(error="weak password", problems=problems), 400
    db = get_db()
    try:
        db.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, hash_password(password)),
        )
        db.commit()
    except db.IntegrityError:
        return jsonify(error="username taken"), 409
    return jsonify(username=username), 201


@bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    user = get_db().execute(
        "SELECT * FROM users WHERE username = ?", (data.get("username", ""),)
    ).fetchone()
    if user is None or not verify_password(data.get("password", ""), user["password_hash"]):
        return jsonify(error="invalid credentials"), 401
    session.clear()
    session["user_id"] = user["id"]
    return jsonify(username=user["username"])


@bp.post("/logout")
def logout():
    session.clear()
    return jsonify(ok=True)
