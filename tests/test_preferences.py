def test_defaults(logged_in):
    assert logged_in.get("/preferences").get_json()["theme"] == "light"


def test_export_requires_login(client):
    assert client.get("/preferences/export").status_code == 401


def test_export_returns_blob(logged_in):
    assert logged_in.get("/preferences/export").get_json()["blob"]
