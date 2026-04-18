import logging

from deps_document_type.domain.exceptions import BaseDocumentTypeException

__all__ = ["error_logger"]

logger = logging.getLogger(__name__)


def error_logger(action, massage):
    def inner(func):  # noqa:  WPS430
        def wrapper(dee):
            try:
                return func(dee)
            except BaseDocumentTypeException as err:
                logger.warning(massage, action, err.code)
            except Exception as err:
                logger.error(massage, action, err.args, exc_info=err)

        return wrapper

    return inner
