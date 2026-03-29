from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from app.models.document import DocumentStatus


class DocumentCreate(BaseModel):
    project_id: UUID
    name: str
    url: str
    status: DocumentStatus
    description: str


class DocumentRead(BaseModel):
    id: UUID
    project_id: UUID
    name: str
    url: str
    status: DocumentStatus
    description: str
    created_at: datetime
    updated_at: datetime