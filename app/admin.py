"""Admin-only user management."""
from flask import Blueprint, g, jsonify

from .auth import login_required
from .db import get_db

bp = Blueprint("admin", __name__, url_prefix="/admin")


def user_count():
    return get_db().execute("SELECT COUNT(*) FROM users").fetchone()[0]


@bp.get("/users")
@login_required
def list_users():
    if not g.user["is_admin"]:
        return jsonify(error="forbidden"), 403
    rows = get_db().execute(
        "SELECT id, username, created_at FROM users ORDER BY id LIMIT 100"
    ).fetchall()
    return jsonify(total=user_count(), users=[dict(r) for r in rows])


@bp.delete("/users/<int:user_id>")
def delete_user(user_id):
    db = get_db()
    db.execute("DELETE FROM notes WHERE user_id = ?", (user_id,))
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()
    return jsonify(deleted=user_id)
