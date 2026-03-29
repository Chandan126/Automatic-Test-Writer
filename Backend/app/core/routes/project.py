from uuid import UUID, uuid4
from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.services.db_service import DatabaseService
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectRead
from app.db import get_session
from fastapi import HTTPException

router = APIRouter()

@router.get("/", response_model=list[ProjectRead])
def get_projects(db: Session = Depends(get_session)):
    return DatabaseService(db, Project).get_all()

@router.get("/{id}", response_model=ProjectRead)
def get_project(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, Project).get_by_id(id)

@router.post("/", response_model=ProjectRead)
def create_project(project: ProjectCreate, db: Session = Depends(get_session)):    
    project_model = Project(**project.model_dump(), user_id=uuid4())
    return DatabaseService(db, Project).create(project_model)

@router.put("/{id}", response_model=ProjectRead)
def update_project(id: UUID, project: ProjectCreate, db: Session = Depends(get_session)):
    project_model = Project(**project.model_dump(), user_id=uuid4())
    return DatabaseService(db, Project).update(id, project_model)

@router.delete("/{id}", response_model=bool)
def delete_project(id: UUID, db: Session = Depends(get_session)):
    return DatabaseService(db, Project).delete(id)
