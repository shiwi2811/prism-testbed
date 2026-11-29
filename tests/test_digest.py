from app.db import get_db
from app.digest import build_digest, rank


def test_rank_orders_by_count():
    assert [e["count"] for e in rank([{"count": 1}, {"count": 3}, {"count": 2}])] == [3, 2, 1]


def test_build_digest(app, logged_in):
    logged_in.post("/notes", json={"title": "a", "body": "b"})
    with app.app_context():
        assert build_digest(get_db()) == [{"username": "alice", "count": 1}]
