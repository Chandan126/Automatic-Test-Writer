from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db import create_db_and_tables
from app.core.routes import project_router, document_router, test_case_router, documents_test_case_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

# Register routes
app.include_router(project_router, prefix="/projects", tags=["projects"])
app.include_router(document_router, prefix="/documents", tags=["documents"])
app.include_router(test_case_router, prefix="/test-cases", tags=["test-cases"])
app.include_router(documents_test_case_router, prefix="/documents-test-cases", tags=["documents-test-cases"])