"""CSV exports."""
import csv
import io

from flask import Blueprint, Response, g, jsonify

from .auth import login_required
from .db import get_db

bp = Blueprint("export", __name__, url_prefix="/export")


@bp.get("/notes.csv")
@login_required
def export_notes_csv():
    rows = get_db().execute(
        "SELECT id, title, tags, created_at FROM notes WHERE user_id = ? ORDER BY id", (g.user["id"],)
    ).fetchall()
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "title", "tags", "created_at"])
    for row in rows:
        writer.writerow([row["id"], row["title"], row["tags"], row["created_at"]])
    response = Response(buffer.getvalue(), mimetype="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=notes.csv"
    return response


@bp.get("/users.csv")
@login_required
def export_users_csv():
    if not g.user["is_admin"]:
        return jsonify(error="forbidden"), 403
    rows = get_db().execute(
        "SELECT id, username, email, created_at FROM users ORDER BY id"
    ).fetchall()
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "username", "email", "created_at"])
    for row in rows:
        writer.writerow([row["id"], row["username"], row["email"], row["created_at"]])
    response = Response(buffer.getvalue(), mimetype="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=users.csv"
    return response
