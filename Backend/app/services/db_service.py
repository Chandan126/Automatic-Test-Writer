from sqlmodel import Session, SQLModel, select
from uuid import UUID
from typing import Type, TypeVar, List, Optional
from fastapi import HTTPException

ModelType = TypeVar("ModelType", bound=SQLModel)


class DatabaseService:
    def __init__(self, session: Session, model: Type[ModelType]):
        self.session = session
        self.model = model

    def get_all(self) -> List[ModelType]:
        return self.session.exec(select(self.model)).all()

    def get_by_id(self, id: UUID) -> Optional[ModelType]:
        obj = self.session.get(self.model, id)
        if not obj:
            raise HTTPException(status_code=404, detail=f"{self.model.__name__} not found")
        return obj

    def create(self, obj: ModelType) -> ModelType:
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def update(self, id: UUID, obj: ModelType) -> Optional[ModelType]:
        existing_obj = self.get_by_id(id)
        if existing_obj:
            update_data = obj.model_dump(exclude_unset=True, exclude={"id", "created_at", "updated_at"})
            for key, value in update_data.items():
                setattr(existing_obj, key, value)
            self.session.add(existing_obj)
            self.session.commit()
            self.session.refresh(existing_obj)
            return existing_obj
        return None

    def delete(self, id: UUID) -> bool:
        existing_obj = self.get_by_id(id)
        if existing_obj:
            self.session.delete(existing_obj)
            self.session.commit()
            return True
        return False
