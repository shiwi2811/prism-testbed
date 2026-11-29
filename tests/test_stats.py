def test_stats_empty(logged_in):
    data = logged_in.get("/profile/me/stats").get_json()
    assert data["note_count"] == 0
    assert data["top_tag"] is None


def test_stats_counts(logged_in):
    logged_in.post("/notes", json={"title": "One", "body": "a b c", "tags": ["x"]})
    logged_in.post("/notes", json={"title": "Two", "body": "a", "tags": ["x", "y"]})
    data = logged_in.get("/profile/me/stats").get_json()
    assert data["note_count"] == 2
    assert data["top_tag"] == "x"
    assert data["longest_note"] == "One"
    assert data["total_words"] == 4
