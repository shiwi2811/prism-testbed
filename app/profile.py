"""Public profiles and profile editing."""
from flask import Blueprint, g, jsonify, request

from .auth import login_required
from .db import get_db
from .utils.text import truncate
from .utils.validation import is_valid_email

bp = Blueprint("profile", __name__, url_prefix="/profile")

MAX_BIO_LENGTH = 280


def _public_view(user):
    return {"username": user["username"], "bio": user["bio"], "joined": user["created_at"]}


@bp.get("/<username>")
def show(username):
    user = get_db().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    if user is None:
        return jsonify(error="not found"), 404
    return jsonify(_public_view(user))


@bp.get("/me")
@login_required
def me():
    view = _public_view(g.user)
    view["email"] = g.user["email"]
    return jsonify(view)


@bp.put("/me")
@login_required
def update():
    data = request.get_json(silent=True) or {}
    bio = truncate(data.get("bio", g.user["bio"]), MAX_BIO_LENGTH)
    email = data.get("email", g.user["email"]).strip()
    if not is_valid_email(email):
        return jsonify(error="invalid email"), 400
    db = get_db()
    db.execute("UPDATE users SET bio = ?, email = ? WHERE id = ?", (bio, email, g.user["id"]))
    db.commit()
    return jsonify(bio=bio, email=email)
