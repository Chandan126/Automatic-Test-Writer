from uuid import UUID
from app.core.tests.utils import create_test_project

# ---------------------------
# TESTS
# ---------------------------


def test_create_project(client):
    response = client.post(
        "/projects/", json={"name": "Test Project", "description": "Test description"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Test Project"
    assert data["description"] == "Test description"
    assert "id" in data
    assert UUID(data["id"])


def test_get_projects(client):
    response = client.get("/projects/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_project_by_id(client):
    project_id = create_test_project(client)

    response = client.get(f"/projects/{project_id}")

    assert response.status_code == 200
    assert response.json()["id"] == project_id


def test_update_project(client):
    project_id = create_test_project(client)

    response = client.put(f"/projects/{project_id}", json={"name": "Updated", "description": "Updated desc"})

    assert response.status_code == 200
    assert response.json()["name"] == "Updated"


def test_delete_project(client):
    project_id = create_test_project(client)

    response = client.delete(f"/projects/{project_id}")
    assert response.status_code == 200

    response = client.get(f"/projects/{project_id}")
    assert response.status_code == 404
