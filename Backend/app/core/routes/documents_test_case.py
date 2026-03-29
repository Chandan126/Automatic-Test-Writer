from uuid import UUID, uuid4
from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.services.db_service import DatabaseService
from app.models.documents_test_case import DocumentsTestCase
from app.schemas.documents_test_case import DocumentsTestCaseCreate, DocumentsTestCaseRead
from app.db import get_session

router = APIRouter()

@router.get("/", response_model=list[DocumentsTestCaseRead])
def get_documents_test_cases(db: Session = Depends(get_session)):
    return DatabaseService(db, DocumentsTestCase).get_all()

@router.get("/{id}", response_model=DocumentsTestCaseRead)
def get_documents_test_case(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, DocumentsTestCase).get_by_id(id)

@router.post("/", response_model=DocumentsTestCaseRead)
def create_documents_test_case(documents_test_case: DocumentsTestCaseCreate, db: Session = Depends(get_session)):
    documents_test_case_model = DocumentsTestCase(**documents_test_case.model_dump())
    return DatabaseService(db, DocumentsTestCase).create(documents_test_case_model)

@router.delete("/{id}", response_model=bool)
def delete_documents_test_case(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, DocumentsTestCase).delete(id)
