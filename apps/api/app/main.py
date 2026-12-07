from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, OperationalError
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.config import get_settings
from app.core.db import get_db
from app.core.errors import (
    DomainError,
    domain_error_handler,
    error_response,
    integrity_error_handler,
    operational_error_handler,
    unexpected_error_handler,
    validation_error_handler,
)
from app.routers import admin, directory, events, members


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(title="MITC IT Club Hub API", lifespan=lifespan)
settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Content-Type", "X-Firebase-Uid", "X-Email"],
)
app.add_exception_handler(DomainError, domain_error_handler)  # type: ignore[arg-type]
app.add_exception_handler(RequestValidationError, validation_error_handler)  # type: ignore[arg-type]
app.add_exception_handler(IntegrityError, integrity_error_handler)  # type: ignore[arg-type]
app.add_exception_handler(OperationalError, operational_error_handler)  # type: ignore[arg-type]
app.add_exception_handler(Exception, unexpected_error_handler)
app.add_exception_handler(StarletteHTTPException, lambda request, exc: error_response(exc.status_code, "http_error", str(exc.detail)))
app.include_router(members.router)
app.include_router(events.router)
app.include_router(directory.router)
app.include_router(admin.router)


@app.get("/health")
def health(session: Session = Depends(get_db)):  # noqa: B008
    session.execute(text("SELECT 1"))
    return {"status": "ok"}
