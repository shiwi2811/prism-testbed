"""Creating and reading notes."""
from flask import Blueprint, current_app, g, jsonify, request

from .auth import login_required
from .db import get_db
from .utils.pagination import page_bounds
from .utils.text import normalize_tags

bp = Blueprint("notes", __name__, url_prefix="/notes")


@bp.post("")
@login_required
def create():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()
    body = data.get("body", "").strip()
    if not title or not body:
        return jsonify(error="title and body are required"), 400
    tags = ",".join(normalize_tags(data.get("tags", [])))
    db = get_db()
    cur = db.execute(
        "INSERT INTO notes (user_id, title, body, tags) VALUES (?, ?, ?, ?)",
        (g.user["id"], title, body, tags),
    )
    db.commit()
    return jsonify(id=cur.lastrowid, title=title, tags=tags), 201


@bp.get("/<int:note_id>")
def show(note_id):
    note = get_db().execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    if note is None:
        return jsonify(error="not found"), 404
    return jsonify(dict(note))


@bp.get("/mine")
@login_required
def mine():
    """The current user's notes, newest first, one page at a time."""
    offset, limit = page_bounds(
        request.args.get("page", 1), request.args.get("per_page", 10), current_app.config["MAX_PER_PAGE"]
    )
    rows = get_db().execute(
        "SELECT * FROM notes WHERE user_id = ? ORDER BY id DESC", (g.user["id"],)
    ).fetchall()
    page = rows[offset : offset + limit]
    return jsonify(total=len(rows), notes=[dict(r) for r in page])
