from uuid import UUID
from app.core.tests.utils import create_test_project

# ---------------------------   
# TEST DATABASE SETUP
# ---------------------------

def create_test_document(client, project_id):
    response = client.post("/documents/", json={
        "project_id": project_id,
        "name": "Test Document",
        "description": "Test doc description",
        "url": "http://example.com/doc.pdf",
        "status": "uploaded"
    })
    return response.json()["id"]

def create_test_test_case(client, project_id):
    response = client.post("/test-cases/", json={
        "project_id": project_id,
        "name": "Test Case",
        "description": "Test case description",
        "content": ["Step 1", "Step 2"]
    })
    return response.json()["id"]

# ---------------------------
# TESTS
# ---------------------------

def test_create_documents_test_case(client):
    project_id = create_test_project(client)
    
    # Create document
    doc_id = create_test_document(client, project_id)
    
    # Create test case
    tc_id = create_test_test_case(client, project_id)
    
    # Create junction
    response = client.post("/documents-test-cases/", json={
        "document_id": doc_id,
        "test_case_id": tc_id
    })

    assert response.status_code == 200
    data = response.json()
    assert data["document_id"] == doc_id
    assert data["test_case_id"] == tc_id
    assert "id" in data
    assert UUID(data["id"])


def test_get_documents_test_cases(client):
    response = client.get("/documents-test-cases/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_documents_test_case_by_id(client):
    project_id = create_test_project(client)
    
    # Create document
    doc_id = create_test_document(client, project_id)
    
    # Create test case
    tc_id = create_test_test_case(client, project_id)
    
    # Create junction
    junction_res = client.post("/documents-test-cases/", json={
        "document_id": doc_id,
        "test_case_id": tc_id
    })
    junction_id = junction_res.json()["id"]
    
    response = client.get(f"/documents-test-cases/{junction_id}")
    assert response.status_code == 200
    assert response.json()["id"] == junction_id


def test_delete_documents_test_case(client):
    project_id = create_test_project(client)
    
    # Create document
    doc_id = create_test_document(client, project_id)
    
    # Create test case
    tc_id = create_test_test_case(client, project_id)
    
    # Create junction
    junction_res = client.post("/documents-test-cases/", json={
        "document_id": doc_id,
        "test_case_id": tc_id
    })
    junction_id = junction_res.json()["id"]

    response = client.delete(f"/documents-test-cases/{junction_id}")
    assert response.status_code == 200

    response = client.get(f"/documents-test-cases/{junction_id}")
    assert response.status_code == 404