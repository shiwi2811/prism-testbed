"""Weekly activity digest."""


def rank(entries):
    """Sort digest entries by note count, highest first."""
    ranked = []
    for entry in entries:
        pos = 0
        while pos < len(ranked) and ranked[pos]["count"] >= entry["count"]:
            pos += 1
        ranked.insert(pos, entry)
    return ranked


def build_digest(db, limit=500):
    """Return [{username, count}] for up to `limit` users, most active first."""
    users = db.execute("SELECT id, username FROM users ORDER BY id LIMIT ?", (limit,)).fetchall()
    entries = []
    for user in users:
        count = db.execute("SELECT COUNT(*) FROM notes WHERE user_id = ?", (user["id"],)).fetchone()[0]
        entries.append({"username": user["username"], "count": count})
    return rank(entries)
