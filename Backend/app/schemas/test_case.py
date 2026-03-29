from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import List, Optional


class TestCaseCreate(BaseModel):
    name: str
    content: List[str]
    description: Optional[str]
    project_id: UUID


class TestCaseRead(BaseModel):
    id: UUID
    name: str
    description: Optional[str]
    content: List[str]
    project_id: UUID
    created_at: datetime
    updated_at: datetime