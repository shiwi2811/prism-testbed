def test_backup_forbidden_for_regular_user(logged_in):
    assert logged_in.post("/admin/backups", json={"name": "x"}).status_code == 403
    assert logged_in.get("/admin/backups").status_code == 403
