def test_register_and_login(client, user):
    resp = client.post("/auth/login", json=user)
    assert resp.status_code == 200
    assert resp.get_json()["username"] == "alice"


def test_register_rejects_bad_input(client):
    resp = client.post("/auth/register", json={"username": "a", "email": "x@y.io", "password": "password1"})
    assert resp.status_code == 400
    resp = client.post("/auth/register", json={"username": "bob", "email": "nope", "password": "password1"})
    assert resp.get_json()["error"] == "invalid email"
    resp = client.post("/auth/register", json={"username": "bob", "email": "b@y.io", "password": "short"})
    assert resp.get_json()["error"] == "weak password"


def test_duplicate_username(client, user):
    assert client.post("/auth/register", json=user).status_code == 409


def test_wrong_password(client, user):
    resp = client.post("/auth/login", json={"username": "alice", "password": "wrong-pass1"})
    assert resp.status_code == 401


def test_logout_clears_session(logged_in):
    assert logged_in.get("/profile/me").status_code == 200
    logged_in.post("/auth/logout")
    assert logged_in.get("/profile/me").status_code == 401
