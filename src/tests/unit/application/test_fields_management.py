from typing import Type

import pytest

from deps_document_type.application import Application
from deps_document_type.domain.exceptions import (
    FieldAlreadyExistsError,
    FieldNotFoundError,
    NotFoundError,
)
from deps_document_type.domain.model import DocumentType, Extractor
from deps_document_type.domain.model.document_type.interfaces import (
    IDocumentTypeRepository,
)
from tests.factories import FieldFactory
from tests.fakes import FakeEventPublisher

FIRST_ELEMENT: int = 0
LAST_ELEMENT: int = -1


def test_add_field__document_type_doesnt_exist__not_found_error(
    application: Application,
    test_document_type: DocumentType,
) -> None:
    field = FieldFactory(document_type_id=test_document_type.id)
    with pytest.raises(NotFoundError):
        application.create_document_type_field(
            document_type_id=test_document_type.id.id,
            tenant_id=test_document_type.tenant.id,
            code=field.code,
            name=field.name,
            type_=field.field_type,
            required=field.required,
            confidential=field.confidential,
            read_only=field.read_only,
            field_data=field.field_data,
            order=field.order,
        )


@pytest.mark.parametrize(
    "document_type__with_extractor__name",
    [
        "test_document_type_prototype_with_field",
        "test_document_type_template_with_field",
    ],
)
def test_add_field__field_exists__already_exists_error(
    application: Application,
    document_type__with_extractor__name: str,
    fake_document_type_repository: IDocumentTypeRepository,
    domain_event_publisher: FakeEventPublisher,
    request,
) -> None:
    document_type__with_extractor = request.getfixturevalue(
        document_type__with_extractor__name
    )

    fake_document_type_repository.save(document_type__with_extractor)
    field = document_type__with_extractor.extractor.fields[FIRST_ELEMENT]

    with pytest.raises(FieldAlreadyExistsError):
        application.create_document_type_field(
            document_type_id=document_type__with_extractor.id.id,
            tenant_id=document_type__with_extractor.tenant.id,
            code=field.code,
            name=field.name,
            type_=field.field_type,
            required=field.required,
            confidential=field.confidential,
            read_only=field.read_only,
            field_data=field.field_data,
            order=field.order,
        )


@pytest.mark.parametrize(
    "document_type__with_extractor__name",
    [
        "test_document_type_prototype_with_field",
        "test_document_type_template_with_field",
    ],
)
def test_add_field__document_type_exists__added(
    application: Application,
    document_type__with_extractor__name: str,
    fake_document_type_repository: IDocumentTypeRepository,
    domain_event_publisher: FakeEventPublisher,
    request,
) -> None:
    document_type__with_extractor = request.getfixturevalue(
        document_type__with_extractor__name
    )

    fake_document_type_repository.save(document_type__with_extractor)
    field = FieldFactory(document_type_id=document_type__with_extractor.id)

    application.create_document_type_field(
        document_type_id=document_type__with_extractor.id.id,
        tenant_id=document_type__with_extractor.tenant.id,
        code=field.code,
        name=field.name,
        type_=field.field_type,
        required=field.required,
        confidential=field.confidential,
        read_only=field.read_only,
        field_data=field.field_data,
        order=field.order,
    )

    added_field = fake_document_type_repository.find_by_id_for_tenant(
        document_type__with_extractor.id.id,
        document_type__with_extractor.tenant.id,
    ).extractor.fields[LAST_ELEMENT]
    assert added_field == field


def test_update_field__document_type_doesnt_exist__not_found_error(
    application: Application,
    test_document_type: DocumentType,
) -> None:
    field = FieldFactory(document_type_id=test_document_type.id)
    with pytest.raises(NotFoundError):
        application.update_document_type_field(
            document_type_id=test_document_type.id.id,
            tenant_id=test_document_type.tenant.id,
            code=field.code,
            name=field.name,
            type_=field.field_type,
            required=field.required,
            confidential=field.confidential,
            read_only=field.read_only,
            field_data=field.field_data,
            order=field.order,
        )


@pytest.mark.parametrize(
    "document_type__with_extractor__name",
    [
        "test_document_type_prototype_with_field",
        "test_document_type_template_with_field",
    ],
)
def test_update_field__field_doesnt_exist__not_found_error(
    application: Application,
    document_type__with_extractor__name: str,
    fake_document_type_repository: IDocumentTypeRepository,
    domain_event_publisher: FakeEventPublisher,
    request,
) -> None:
    document_type__with_extractor = request.getfixturevalue(
        document_type__with_extractor__name
    )

    fake_document_type_repository.save(document_type__with_extractor)
    field = FieldFactory(document_type_id=document_type__with_extractor.id)

    with pytest.raises(FieldNotFoundError):
        application.update_document_type_field(
            document_type_id=document_type__with_extractor.id.id,
            tenant_id=document_type__with_extractor.tenant.id,
            code=field.code,
            name=field.name,
            type_=field.field_type,
            required=field.required,
            confidential=field.confidential,
            read_only=field.read_only,
            field_data=field.field_data,
            order=field.order,
        )


@pytest.mark.parametrize(
    "document_type__with_extractor__name",
    [
        "test_document_type_prototype_with_field",
        "test_document_type_template_with_field",
    ],
)
def test_update_field__field_exists__updated_event_pushed(
    application: Application,
    document_type__with_extractor__name: str,
    fake_document_type_repository: IDocumentTypeRepository,
    domain_event_publisher: FakeEventPublisher,
    request,
) -> None:
    document_type__with_extractor = request.getfixturevalue(
        document_type__with_extractor__name
    )

    fake_document_type_repository.save(document_type__with_extractor)
    field = FieldFactory(
        document_type_id=document_type__with_extractor.id,
        code=document_type__with_extractor.extractor.fields[FIRST_ELEMENT].code,
    )

    application.update_document_type_field(
        document_type_id=document_type__with_extractor.id.id,
        tenant_id=document_type__with_extractor.tenant.id,
        code=field.code,
        name=field.name,
        type_=field.field_type,
        required=field.required,
        confidential=field.confidential,
        read_only=field.read_only,
        field_data=field.field_data,
        order=field.order,
    )

    updated_field = fake_document_type_repository.find_by_id_for_tenant(
        document_type__with_extractor.id.id,
        document_type__with_extractor.tenant.id,
    ).extractor.fields[FIRST_ELEMENT]
    assert updated_field == field


def test_delete_field__document_type_doesnt_exist__not_found_error(
    application: Application,
    test_document_type: DocumentType,
) -> None:
    field = FieldFactory(document_type_id=test_document_type.id)
    with pytest.raises(NotFoundError):
        application.delete_document_type_field(
            document_type_id=test_document_type.id.id,
            tenant_id=test_document_type.tenant.id,
            field_code=field.code,
        )


@pytest.mark.parametrize(
    "document_type__with_extractor__name",
    [
        "test_document_type_prototype_with_field",
        "test_document_type_template_with_field",
    ],
)
def test_delete_field__field_doesnt_exist__not_found_error(
    application: Application,
    document_type__with_extractor__name: str,
    fake_document_type_repository: IDocumentTypeRepository,
    domain_event_publisher: FakeEventPublisher,
    request,
) -> None:
    document_type__with_extractor = request.getfixturevalue(
        document_type__with_extractor__name
    )

    fake_document_type_repository.save(document_type__with_extractor)
    field = FieldFactory(document_type_id=document_type__with_extractor.id)

    with pytest.raises(FieldNotFoundError):
        application.delete_document_type_field(
            document_type_id=document_type__with_extractor.id.id,
            tenant_id=document_type__with_extractor.tenant.id,
            field_code=field.code,
        )


@pytest.mark.parametrize(
    "document_type__with_extractor__name",
    [
        "test_document_type_prototype_with_field",
        "test_document_type_template_with_field",
    ],
)
def test_delete_field__field_exists__field_deleted__event_published(
    application: Application,
    document_type__with_extractor__name: str,
    fake_document_type_repository: IDocumentTypeRepository,
    domain_event_publisher: FakeEventPublisher,
    request,
) -> None:
    document_type__with_extractor = request.getfixturevalue(
        document_type__with_extractor__name
    )

    fake_document_type_repository.save(document_type__with_extractor)
    field = document_type__with_extractor.extractor.fields[FIRST_ELEMENT]

    assert fake_document_type_repository.find_by_id_for_tenant(
        document_type__with_extractor.id.id,
        document_type__with_extractor.tenant.id,
    ).extractor.fields[FIRST_ELEMENT]

    application.delete_document_type_field(
        document_type_id=document_type__with_extractor.id.id,
        tenant_id=document_type__with_extractor.tenant.id,
        field_code=field.code,
    )

    document_type = fake_document_type_repository.find_by_id_for_tenant(
        document_type__with_extractor.id.id,
        document_type__with_extractor.tenant.id,
    )
    assert document_type.extractor.fields == []
