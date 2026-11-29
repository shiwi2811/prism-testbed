def test_list_users_forbidden_for_regular_user(logged_in):
    assert logged_in.get("/admin/users").status_code == 403


def test_list_users_requires_login(client):
    assert client.get("/admin/users").status_code == 401
