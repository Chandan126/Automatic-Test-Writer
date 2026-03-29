from sqlmodel import SQLModel, Field, Column
from datetime import datetime
from uuid import UUID, uuid4
from sqlalchemy import ForeignKey
from enum import Enum

class DocumentStatus(str, Enum):
    PROCESSING = "processing"
    COMPLETED = "completed"
    UPLOADED = "uploaded"

class Document(SQLModel, table=True):
    __tablename__ = "document"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    description: str
    url: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    project_id: UUID = Field(
        sa_column=Column(
            ForeignKey("project.id", ondelete="CASCADE")
        )
    )
    status: DocumentStatus = Field(default=DocumentStatus.UPLOADED)
    

    