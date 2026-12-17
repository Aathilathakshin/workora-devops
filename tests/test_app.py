
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_about_page(client):
    response = client.get("/about")
    assert response.status_code == 200


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_version_endpoint(client):
    response = client.get("/version")
    assert response.status_code == 200
    assert "version" in response.json


def test_visits_endpoint(client):
    response = client.get("/visits")
    assert response.status_code == 200
    assert "visits" in response.json


def test_list_notes(client):
    response = client.get("/api/notes")
    assert response.status_code == 200
    assert response.json == []


def test_create_note(client):
    response = client.post(
        "/api/notes",
        json={"text": "Test Note"}
    )

    assert response.status_code == 201
    assert response.json["text"] == "Test Note"


def test_get_note(client):
    create_response = client.post(
        "/api/notes",
        json={"text": "Test Note"}
    )

    note_id = create_response.json["id"]

    response = client.get(f"/api/notes/{note_id}")

    assert response.status_code == 200
    assert response.json["text"] == "Test Note"


def test_delete_note(client):
    create_response = client.post(
        "/api/notes",
        json={"text": "Delete Test"}
    )

    note_id = create_response.json["id"]

    response = client.delete(f"/api/notes/{note_id}")

    assert response.status_code == 204


def test_create_note_without_text(client):
    response = client.post(
        "/api/notes",
        json={}
    )

    assert response.status_code == 400


def test_get_nonexistent_note(client):
    response = client.get("/api/notes/999")
    assert response.status_code == 404
