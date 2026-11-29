import pytest

from app import create_app
from app.db import init_db


@pytest.fixture
def app(tmp_path):
    app = create_app({"TESTING": True, "DATABASE": str(tmp_path / "test.db"), "SECRET_KEY": "test"})
    with app.app_context():
        init_db()
    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def user(client):
    creds = {"username": "alice", "email": "alice@example.com", "password": "password123"}
    assert client.post("/auth/register", json=creds).status_code == 201
    return creds


@pytest.fixture
def logged_in(client, user):
    assert client.post("/auth/login", json=user).status_code == 200
    return client
