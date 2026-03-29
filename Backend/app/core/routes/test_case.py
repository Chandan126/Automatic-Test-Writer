from uuid import UUID
from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.services.db_service import DatabaseService
from app.models.test_case import TestCase
from app.schemas.test_case import TestCaseCreate, TestCaseRead
from app.db import get_session
from app.core.routes.utils import validate_project

router = APIRouter()

@router.get("/", response_model=list[TestCaseRead])
def get_test_cases(db: Session = Depends(get_session)):
    return DatabaseService(db, TestCase).get_all()

@router.get("/{id}", response_model=TestCaseRead)
def get_test_case(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, TestCase).get_by_id(id)

@router.post("/", response_model=TestCaseRead)
def create_test_case(test_case: TestCaseCreate, db: Session = Depends(get_session)):
    test_case_model = TestCase(**test_case.model_dump())
    validate_project(db, test_case.project_id)
    return DatabaseService(db, TestCase).create(test_case_model)

@router.put("/{id}", response_model=TestCaseRead)
def update_test_case(id: UUID, test_case: TestCaseCreate, db: Session = Depends(get_session)):
    test_case_model = TestCase(**test_case.model_dump())
    validate_project(db, test_case.project_id)
    return DatabaseService(db, TestCase).update(id, test_case_model)

@router.delete("/{id}", response_model=bool)
def delete_test_case(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, TestCase).delete(id)
