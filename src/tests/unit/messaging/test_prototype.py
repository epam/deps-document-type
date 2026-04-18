import pytest

from deps_document_type.domain.exceptions import NotFoundError
from deps_document_type.messaging.handlers import (
    prototype_deleted_handler,
    prototype_updated_handler,
)


@pytest.mark.prototype
def test_updated__ok(prototype_updated_envelope, application_mock):
    application_mock.update_document_type_with_prototype.return_value = None

    prototype_updated_handler(prototype_updated_envelope)

    event = prototype_updated_envelope.event
    application_mock.update_document_type_with_prototype.assert_called_once_with(
        prototype_id=event.prototype_id,
        tenant_id=event.tenant_id,
        language=event.language,
        engine=event.engine,
        description=event.description,
    )


@pytest.mark.prototype
def test_updated__error__caught(prototype_updated_envelope, application_mock):
    application_mock.update_document_type_with_prototype.side_effect = NotFoundError

    prototype_updated_handler(prototype_updated_envelope)


@pytest.mark.prototype
def test_deleted__ok(prototype_deleted_envelope, application_mock):
    application_mock.delete_document_type.return_value = None

    prototype_deleted_handler(prototype_deleted_envelope)

    event = prototype_deleted_envelope.event
    application_mock.delete_document_type.assert_called_once_with(
        document_type_id=event.prototype_id,
        tenant_id=event.tenant_id,
    )


@pytest.mark.prototype
def test_deleted__error__caught(prototype_deleted_envelope, application_mock):
    application_mock.delete_document_type.side_effect = NotFoundError

    prototype_deleted_handler(prototype_deleted_envelope)
