from uuid import UUID
from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.services.db_service import DatabaseService
from app.models.document import Document
from app.schemas.document import DocumentCreate, DocumentRead
from app.db import get_session
from app.core.routes.utils import validate_project

router = APIRouter()

@router.get("/", response_model=list[DocumentRead])
def get_documents(db: Session = Depends(get_session)):
    return DatabaseService(db, Document).get_all()

@router.get("/{id}", response_model=DocumentRead)
def get_document(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, Document).get_by_id(id)

@router.post("/", response_model=DocumentRead)
def create_document(document: DocumentCreate, db: Session = Depends(get_session)):
    document_model = Document(**document.model_dump())
    validate_project(db, document.project_id)
    return DatabaseService(db, Document).create(document_model)

@router.put("/{id}", response_model=DocumentRead)
def update_document(id: UUID, document: DocumentCreate, db: Session = Depends(get_session)):
    document_model = Document(**document.model_dump())
    validate_project(db, document.project_id)
    return DatabaseService(db, Document).update(id, document_model)

@router.delete("/{id}", response_model=bool)
def delete_document(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, Document).delete(id)