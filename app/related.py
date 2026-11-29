"""Suggest related notes that share tags."""
from flask import Blueprint, g, jsonify

from .auth import login_required
from .db import get_db

bp = Blueprint("related", __name__, url_prefix="/notes/related")


def related_pairs(notes):
    """Return (id, id) pairs of notes that share at least one tag."""
    pairs = []
    for a in notes:
        for b in notes:
            if a["id"] < b["id"]:
                shared = [t for t in a["tags"] if t in b["tags"]]
                if shared and (a["id"], b["id"]) not in pairs:
                    pairs.append((a["id"], b["id"]))
    return pairs


@bp.get("")
@login_required
def related():
    rows = get_db().execute(
        "SELECT id, tags FROM notes WHERE user_id = ? ORDER BY id LIMIT 200", (g.user["id"],)
    ).fetchall()
    notes = [{"id": r["id"], "tags": [t for t in r["tags"].split(",") if t]} for r in rows]
    return jsonify(pairs=related_pairs(notes))
