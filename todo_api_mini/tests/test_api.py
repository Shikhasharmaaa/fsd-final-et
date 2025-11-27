import pytest
import json
from app import app as flask_app

@pytest.fixture
def client():
    flask_app.config['TESTING'] = True
    with flask_app.test_client() as client:
        # reset store before each test
        client.post("/reset")
        yield client

def test_create_and_get(client):
    rv = client.post("/todos", json={"title": "Test todo"})
    assert rv.status_code == 201
    data = rv.get_json()
    assert data["title"] == "Test todo"
    tid = data["id"]

    rv2 = client.get(f"/todos/{tid}")
    assert rv2.status_code == 200
    got = rv2.get_json()
    assert got["id"] == tid

def test_update_and_delete(client):
    rv = client.post("/todos", json={"title": "One"})
    tid = rv.get_json()["id"]
    rv2 = client.put(f"/todos/{tid}", json={"title": "One updated", "completed": True})
    assert rv2.status_code == 200
    got = rv2.get_json()
    assert got["title"] == "One updated"
    assert got["completed"] is True

    rv3 = client.delete(f"/todos/{tid}")
    assert rv3.status_code == 200
    assert client.get(f"/todos/{tid}").status_code == 404
