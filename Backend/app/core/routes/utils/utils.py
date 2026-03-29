
from app.models.project import Project
from app.models.document import Document
from app.models.test_case import TestCase
from fastapi import HTTPException

def validate_project(db, project_id):
    project = db.get(Project, project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    return project

def validate_document(db, document_id):
    document = db.get(Document, document_id)
    if not document:
        raise HTTPException(404, "Document not found")
    return document

def validate_test_case(db, test_case_id):
    test_case = db.get(TestCase, test_case_id)
    if not test_case:
        raise HTTPException(404, "Test case not found")
    return test_case
