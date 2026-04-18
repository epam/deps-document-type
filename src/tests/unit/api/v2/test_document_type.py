from http import HTTPStatus

from starlette.testclient import TestClient

from deps_document_type import constants
from deps_document_type.domain.model import DocumentType, Tenant
from deps_document_type.domain.model.document_type.interfaces import (
    IDocumentTypeRepository,
)


def test_get_or_create_document_type__get_exists(
    test_document_type: DocumentType,
    fake_document_type_repository: IDocumentTypeRepository,
    client_test_tenant: TestClient,
):
    endpoint = constants.BASE_API_PREFIX + constants.V2_PREFIX + "/types"
    fake_document_type_repository.save(test_document_type)

    expected_response = {
        "id": test_document_type.id.id,
        "tenantId": test_document_type.tenant.id,
        "documentType": test_document_type.name.name,
        "fields": [],
        "engine": None,
        "language": None,
        "extractionType": None,
        "description": test_document_type.description,
        "createdAt": test_document_type.created_at.isoformat().replace("+00:00", "Z"),
        "llmType": None,
    }

    response = client_test_tenant.get(f"{endpoint}/{test_document_type.name.name}")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == expected_response


def test_get_or_create_document_type__created_new(
    fake_document_type_repository: IDocumentTypeRepository,
    client_test_tenant: TestClient,
    test_tenant: Tenant,
):
    test_document_type_name = "test_document_type"
    document_type_not_exist = fake_document_type_repository.find_by_name_for_tenant(
        test_document_type_name, test_tenant.id
    )

    endpoint = constants.BASE_API_PREFIX + constants.V2_PREFIX + "/types"
    response = client_test_tenant.get(f"{endpoint}/{test_document_type_name}")

    document_type_exist = fake_document_type_repository.find_by_name_for_tenant(
        test_document_type_name, test_tenant.id
    )

    assert document_type_not_exist is None
    assert response.status_code == HTTPStatus.OK
    assert document_type_exist is not None


def test_create_empty_document_type__success(
    test_document_type: DocumentType,
    client_test_tenant: TestClient,
    fake_document_type_repository: IDocumentTypeRepository,
):
    endpoint = constants.BASE_API_PREFIX + constants.V2_PREFIX + "/types"
    request = {
        "name": test_document_type.name.name,
        "description": test_document_type.description,
    }

    response = client_test_tenant.post(endpoint, json=request)
    document_type = fake_document_type_repository.find_by_name_for_tenant(
        test_document_type.name.name,
        test_document_type.tenant.id,
    )

    assert response.status_code == HTTPStatus.CREATED

    assert document_type.name.name == test_document_type.name.name
    assert document_type.description == test_document_type.description
    assert document_type.extraction_type is None
