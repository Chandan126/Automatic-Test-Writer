from uuid import UUID
from app.core.tests.utils import create_test_project

# ---------------------------
# TEST HELPER FUNCTIONS
# ---------------------------

def create_test_document(client, project_id, **overrides):
    """Create a test document with optional field overrides"""
    data = {
        "project_id": project_id,
        "name": "Test Document",
        "description": "Test doc description",
        "url": "http://example.com/doc.pdf",
        "status": "uploaded"
    }
    data.update(overrides)
    response = client.post("/documents/", json=data)
    return response.json()

def validate_document_response(data, expected_id=None, expected_project_id=None):
    """Validate document response structure and data types"""
    assert "id" in data
    assert "name" in data
    assert "description" in data
    assert "url" in data
    assert "status" in data
    assert "project_id" in data
    
    # Validate UUID format
    assert UUID(data["id"])
    assert UUID(data["project_id"])
    
    # Validate expected values if provided
    if expected_id:
        assert data["id"] == expected_id
    if expected_project_id:
        assert data["project_id"] == expected_project_id

# ---------------------------
# TESTS FOR DOCUMENT ENDPOINTS
# ---------------------------

def test_create_document(client):
    project_id = create_test_project(client)
    
    response = client.post("/documents/", json={
        "project_id": project_id,
        "name": "Test Document",
        "description": "Test doc description",
        "url": "http://example.com/doc.pdf",
        "status": "uploaded"
    })

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Document"
    validate_document_response(data, expected_project_id=project_id)


def test_get_document_by_id(client):
    project_id = create_test_project(client)
    doc_data = create_test_document(client, project_id)
    doc_id = doc_data["id"]

    response = client.get(f"/documents/{doc_id}")
    assert response.status_code == 200
    
    data = response.json()
    validate_document_response(data, expected_id=doc_id, expected_project_id=project_id)


def test_update_document(client):
    project_id = create_test_project(client)
    doc_data = create_test_document(client, project_id, name="Old Document")
    doc_id = doc_data["id"]

    response = client.put(f"/documents/{doc_id}", json={
        "project_id": project_id,
        "name": "Updated Document",
        "description": "Updated description",
        "url": "http://example.com/new.pdf",
        "status": "completed"
    })

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Document"
    assert data["description"] == "Updated description"
    assert data["url"] == "http://example.com/new.pdf"
    assert data["status"] == "completed"
    validate_document_response(data, expected_id=doc_id, expected_project_id=project_id)


def test_delete_document(client):
    project_id = create_test_project(client)
    doc_data = create_test_document(client, project_id, name="Delete Document")
    doc_id = doc_data["id"]

    response = client.delete(f"/documents/{doc_id}")
    assert response.status_code == 200

    response = client.get(f"/documents/{doc_id}")
    assert response.status_code == 404

