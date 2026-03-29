from uuid import UUID
from app.core.tests.utils import create_test_project

# ---------------------------
# TESTS FOR TEST CASE ENDPOINTS
# ---------------------------

def test_create_test_case(client):
    project_id = create_test_project(client)
    
    response = client.post("/test-cases/", json={
        "project_id": project_id,
        "name": "Test Case",
        "description": "Test case description",
        "content": ["Step 1", "Step 2", "Step 3"]
    })

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Case"
    assert data["project_id"] == project_id
    assert "id" in data
    assert UUID(data["id"])


def test_get_test_cases(client):
    response = client.get("/test-cases/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_test_case_by_id(client):
    project_id = create_test_project(client)
    
    tc_res = client.post("/test-cases/", json={
        "project_id": project_id,
        "name": "Test Case",
        "description": "Test case description",
        "content": ["Step 1", "Step 2"]
    })
    tc_id = tc_res.json()["id"]

    response = client.get(f"/test-cases/{tc_id}")
    assert response.status_code == 200
    assert response.json()["id"] == tc_id


def test_update_test_case(client):
    project_id = create_test_project(client)
    
    tc_res = client.post("/test-cases/", json={
        "project_id": project_id,
        "name": "Old Test Case",
        "description": "Old description",
        "content": ["Old Step 1", "Old Step 2"]
    })
    tc_id = tc_res.json()["id"]

    response = client.put(f"/test-cases/{tc_id}", json={
        "project_id": project_id,
        "name": "Updated Test Case",
        "description": "Updated description",
        "content": ["New Step 1", "New Step 2", "New Step 3"]
    })

    assert response.status_code == 200
    assert response.json()["name"] == "Updated Test Case"


def test_delete_test_case(client):
    project_id = create_test_project(client)
    
    tc_res = client.post("/test-cases/", json={
        "project_id": project_id,
        "name": "Delete Test Case",
        "description": "Delete description",
        "content": ["Step 1"]
    })
    tc_id = tc_res.json()["id"]

    response = client.delete(f"/test-cases/{tc_id}")
    assert response.status_code == 200

    response = client.get(f"/test-cases/{tc_id}")
    assert response.status_code == 404