
from sqlmodel import SQLModel, Field
from datetime import datetime
from uuid import UUID, uuid4


class Project(SQLModel, table=True):
    __tablename__ = "project"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID
    name: str
    description: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
