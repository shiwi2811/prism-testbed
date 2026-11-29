def test_public_profile(client, user):
    resp = client.get("/profile/alice")
    assert resp.status_code == 200
    assert "email" not in resp.get_json()


def test_missing_profile(client):
    assert client.get("/profile/nobody").status_code == 404


def test_me_requires_login(client):
    assert client.get("/profile/me").status_code == 401


def test_update_bio_and_email(logged_in):
    resp = logged_in.put("/profile/me", json={"bio": "hello", "email": "new@example.com"})
    assert resp.status_code == 200
    assert logged_in.get("/profile/me").get_json()["email"] == "new@example.com"


def test_update_rejects_bad_email(logged_in):
    assert logged_in.put("/profile/me", json={"email": "bad"}).status_code == 400
