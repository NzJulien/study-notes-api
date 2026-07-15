from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_note():
    response = client.post("/notes", json={"title": "Test", "body": "Hello", "tags": ["a"]})
    assert response.status_code == 201
    note_id = response.json()["id"]

    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Test"


def test_get_missing_note():
    response = client.get("/notes/does-not-exist")
    assert response.status_code == 404
