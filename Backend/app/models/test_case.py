from sqlmodel import SQLModel, Field, Column
from datetime import datetime
from uuid import UUID, uuid4
from sqlalchemy import ForeignKey, JSON

class TestCase(SQLModel, table=True):
    __tablename__ = "test_case"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    description: str
    content: list[str] = Field(sa_column=Column(JSON), default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    project_id: UUID = Field(
        sa_column=Column(
            ForeignKey("project.id", ondelete="CASCADE")
        )
    )

    