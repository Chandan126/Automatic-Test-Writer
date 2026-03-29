from sqlmodel import SQLModel, Field, Column
from datetime import datetime
from uuid import UUID, uuid4
from sqlalchemy import ForeignKey, UniqueConstraint

class DocumentsTestCase(SQLModel, table=True):
    __tablename__ = "documents_test_case"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    document_id: UUID = Field(sa_column=Column(ForeignKey("document.id", ondelete="CASCADE")))
    test_case_id: UUID = Field(sa_column=Column(ForeignKey("test_case.id", ondelete="CASCADE")))
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    UniqueConstraint("document_id", "test_case_id")
    