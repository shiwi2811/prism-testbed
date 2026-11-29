"""Writing statistics for a user."""
from flask import Blueprint, g, jsonify

from .auth import login_required
from .db import get_db

bp = Blueprint("stats", __name__, url_prefix="/profile/me")


def user_stats(user_id):
    """Compute every statistic shown on the stats page."""
    db = get_db()
    rows = db.execute(
        "SELECT title, body, tags, created_at FROM notes WHERE user_id = ? ORDER BY created_at", (user_id,)
    ).fetchall()
    stats = {}
    stats["note_count"] = len(rows)
    if not rows:
        stats["tag_counts"] = {}
        stats["top_tag"] = None
        stats["average_title_length"] = 0
        stats["average_words"] = 0
        stats["longest_note"] = None
        stats["first_note_at"] = None
        stats["last_note_at"] = None
        stats["total_words"] = 0
        stats["untagged"] = 0
        return stats
    tag_counts = {}
    untagged = 0
    for row in rows:
        tags = [t for t in row["tags"].split(",") if t]
        if not tags:
            untagged += 1
        for tag in tags:
            if tag in tag_counts:
                tag_counts[tag] += 1
            else:
                tag_counts[tag] = 1
    stats["tag_counts"] = tag_counts
    stats["untagged"] = untagged
    top_tag = None
    top_count = 0
    for tag, count in tag_counts.items():
        if count > top_count or (count == top_count and top_tag is not None and tag < top_tag):
            top_tag = tag
            top_count = count
    stats["top_tag"] = top_tag
    title_total = 0
    for row in rows:
        title_total += len(row["title"])
    stats["average_title_length"] = round(title_total / len(rows), 1)
    word_total = 0
    longest = None
    longest_words = -1
    for row in rows:
        words = len(row["body"].split())
        word_total += words
        if words > longest_words:
            longest_words = words
            longest = row["title"]
    stats["total_words"] = word_total
    stats["average_words"] = round(word_total / len(rows), 1)
    stats["longest_note"] = longest
    stats["first_note_at"] = rows[0]["created_at"]
    stats["last_note_at"] = rows[-1]["created_at"]
    return stats


@bp.get("/stats")
@login_required
def stats():
    return jsonify(user_stats(g.user["id"]))
