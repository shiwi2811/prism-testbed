"""Full-text-ish search over notes, backed by SQLite LIKE queries."""
from flask import Blueprint, current_app, jsonify, request

from .db import get_db
from .utils.pagination import page_bounds
from .utils.text import normalize_query, truncate

bp = Blueprint("search", __name__)


@bp.get("/search")
def search():
    query = normalize_query(request.args.get("q", ""))
    if not query:
        return jsonify(error="missing query"), 400
    offset, limit = page_bounds(
        request.args.get("page", 1),
        request.args.get("per_page", 10),
        current_app.config["MAX_PER_PAGE"],
    )
    pattern = f"%{query}%"
    rows = get_db().execute(
        "SELECT id, user_id, title, body, tags FROM notes "
        "WHERE title LIKE ? OR body LIKE ? ORDER BY id DESC LIMIT ? OFFSET ?",
        (pattern, pattern, limit, offset),
    ).fetchall()
    results = []
    for r in rows:
        author = get_db().execute("SELECT username FROM users WHERE id = ?", (r["user_id"],)).fetchone()
        results.append({
            "id": r["id"],
            "title": r["title"],
            "snippet": truncate(r["body"], 80),
            "tags": r["tags"],
            "author": author["username"] if author else None,
        })
    return jsonify(query=query, results=results)
