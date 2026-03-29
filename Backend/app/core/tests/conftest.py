import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.pool import StaticPool

from app.main import app
from app.db import get_session

# ---------------------------
# TEST DATABASE SETUP
# ---------------------------

engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False}, poolclass=StaticPool)


@pytest.fixture(name="session")
def session_fixture():
    # These imports are needed for SQLModel.metadata.create_all() to work properly
    from app.models import Project, Document, TestCase, DocumentsTestCase  
    
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    SQLModel.metadata.drop_all(engine)


# ---------------------------
# DEPENDENCY OVERRIDE
# ---------------------------

@pytest.fixture(name="client")
def client_fixture(session: Session):

    def get_test_session():
        return session

    app.dependency_overrides[get_session] = get_test_session

    client = TestClient(app)

    yield client

    app.dependency_overrides.clear()
