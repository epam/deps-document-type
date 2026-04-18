import logging
from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from starlette import status
from starlette.requests import Request

from deps_document_type.domain.exceptions import (
    AttachmentConflict,
    BaseDocumentTypeException,
    IllegalArgument,
    NotFoundError,
)
from deps_document_type.shared.serializers import ErrorModel

logger = logging.getLogger(__name__)


def json_document_type_exception_error_handler(
    error: BaseDocumentTypeException, status_code: int
):
    return JSONResponse(
        status_code=status_code,
        content=ErrorModel(code=error.code, message=str(error)).dict(),
    )  # noqa: WPS221


def register_error_handler(app: FastAPI) -> None:
    @app.exception_handler(BaseDocumentTypeException)
    def handle_document_type_exception(  # noqa: WPS430
        req: Request, error: BaseDocumentTypeException
    ):
        mapper = [
            (NotFoundError, HTTPStatus.NOT_FOUND),
            (IllegalArgument, HTTPStatus.UNPROCESSABLE_ENTITY),
            (AttachmentConflict, HTTPStatus.CONFLICT),
            (BaseDocumentTypeException, HTTPStatus.BAD_REQUEST),
        ]

        for error_type, status_code in mapper:
            if issubclass(type(error), error_type):
                return json_document_type_exception_error_handler(error, status_code)

    @app.exception_handler(ValidationError)
    def bad_request(req: Request, exc: ValidationError):  # noqa: WPS430
        return JSONResponse(
            status_code=HTTPStatus.BAD_REQUEST,
            content=ErrorModel(code="bad_request", message=str(exc)).dict(),
        )

    @app.exception_handler(Exception)
    def handle_all_errors(req: Request, error: Exception):  # noqa: WPS430
        logger.error(f"Unhandled error {error}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=ErrorModel(code="unhandled_error", message=str(error)).dict(),
        )
