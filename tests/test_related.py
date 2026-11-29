from app.related import related_pairs


def test_related_pairs():
    notes = [{"id": 1, "tags": ["a"]}, {"id": 2, "tags": ["a", "b"]}, {"id": 3, "tags": ["c"]}]
    assert related_pairs(notes) == [(1, 2)]


def test_related_endpoint(logged_in):
    logged_in.post("/notes", json={"title": "x", "body": "y", "tags": ["t"]})
    logged_in.post("/notes", json={"title": "z", "body": "w", "tags": ["t"]})
    assert logged_in.get("/notes/related").get_json()["pairs"] == [[1, 2]]
