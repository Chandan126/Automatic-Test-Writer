from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class DocumentsTestCaseCreate(BaseModel):
    document_id: UUID
    test_case_id: UUID


class DocumentsTestCaseRead(BaseModel):
    id: UUID
    document_id: UUID
    test_case_id: UUID
    created_at: datetime
    updated_at: datetime