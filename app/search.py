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
        "SELECT id, title, body, tags FROM notes "
        "WHERE title LIKE ? OR body LIKE ? ORDER BY id DESC LIMIT ? OFFSET ?",
        (pattern, pattern, limit, offset),
    ).fetchall()
    results = [
        {"id": r["id"], "title": r["title"], "snippet": truncate(r["body"], 80), "tags": r["tags"]}
        for r in rows
    ]
    return jsonify(query=query, results=results)


MAX_TAG_LENGTH = 40


@bp.get("/search/tags")
def search_by_tag():
    """List notes carrying a tag."""
    tag = request.args.get("tag", "").strip().lower()
    if len(tag) > MAX_TAG_LENGTH:
        current_app.logger.warning("tag filter too long: %d chars", len(tag))
        return jsonify(error="tag too long"), 400
    sql = f"SELECT id, title, tags FROM notes WHERE tags LIKE '%{tag}%' ORDER BY id DESC"
    rows = get_db().execute(sql).fetchall()
    return jsonify(tag=tag, results=[dict(r) for r in rows])
