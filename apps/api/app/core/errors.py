from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, OperationalError


class DomainError(Exception):
    def __init__(self, status_code: int, code: str, detail: str):
        self.status_code = status_code
        self.code = code
        self.detail = detail


class NotFoundError(DomainError):
    def __init__(self, code: str, detail: str):
        super().__init__(404, code, detail)


class ConflictError(DomainError):
    def __init__(self, code: str, detail: str):
        super().__init__(409, code, detail)


def error_response(status_code: int, code: str, detail: str) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"error": code, "detail": detail})


async def domain_error_handler(_: Request, exc: DomainError) -> JSONResponse:
    return error_response(exc.status_code, exc.code, exc.detail)


async def validation_error_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
    return error_response(422, "validation_error", "Invalid request data")


async def integrity_error_handler(_: Request, __: IntegrityError) -> JSONResponse:
    return error_response(409, "conflict", "The request conflicts with existing data")


async def operational_error_handler(_: Request, __: OperationalError) -> JSONResponse:
    return error_response(503, "database_unavailable", "Database is temporarily unavailable")


async def unexpected_error_handler(_: Request, __: Exception) -> JSONResponse:
    return error_response(500, "internal_error", "Internal server error")
