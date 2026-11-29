def test_export_notes_csv(logged_in):
    logged_in.post("/notes", json={"title": "A", "body": "b"})
    resp = logged_in.get("/export/notes.csv")
    assert resp.mimetype == "text/csv"
    assert resp.data.decode().splitlines()[1].endswith(",A,,") is False
    assert "A" in resp.data.decode()


def test_export_users_forbidden(logged_in):
    assert logged_in.get("/export/users.csv").status_code == 403
