def _make_notes(client):
    for i in range(3):
        resp = client.post("/notes", json={"title": f"Flask tip {i}", "body": "Use blueprints", "tags": ["Web", "python"]})
        assert resp.status_code == 201
    client.post("/notes", json={"title": "Groceries", "body": "milk and eggs"})


def test_create_note_requires_login(client):
    assert client.post("/notes", json={"title": "t", "body": "b"}).status_code == 401


def test_create_and_show_note(logged_in):
    resp = logged_in.post("/notes", json={"title": "T", "body": "B", "tags": "b,a,a"})
    assert resp.get_json()["tags"] == "a,b"
    note_id = resp.get_json()["id"]
    assert logged_in.get(f"/notes/{note_id}").get_json()["title"] == "T"
    assert logged_in.get("/notes/999").status_code == 404


def test_create_note_validation(logged_in):
    assert logged_in.post("/notes", json={"title": ""}).status_code == 400


def test_search_finds_matching_notes(logged_in):
    _make_notes(logged_in)
    data = logged_in.get("/search?q=flask").get_json()
    assert len(data["results"]) == 3
    assert logged_in.get("/search?q=milk").get_json()["results"][0]["title"] == "Groceries"


def test_search_pagination(logged_in):
    _make_notes(logged_in)
    data = logged_in.get("/search?q=flask&per_page=2&page=2").get_json()
    assert len(data["results"]) == 1


def test_search_requires_query(client):
    assert client.get("/search?q=%20").status_code == 400


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_my_notes_pagination(logged_in):
    _make_notes(logged_in)
    data = logged_in.get("/notes/mine?per_page=3&page=2").get_json()
    assert data["total"] == 4
    assert len(data["notes"]) == 1
