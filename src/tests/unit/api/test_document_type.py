import uuid
from http import HTTPStatus

from deps_document_type import constants
from deps_document_type.domain.model import DocumentType


class TestTypesAPI:
    endpoint = constants.API_PREFIX + "/types"

    def test_get_types(
        self, test_document_type, fake_document_type_repository, client_test_tenant
    ):
        fake_document_type_repository.save(test_document_type)
        expected_response = [
            {
                "id": test_document_type.id.id,
                "tenantId": test_document_type.tenant.id,
                "documentType": test_document_type.name.name,
                "fields": [],
                "engine": None,
                "language": None,
                "extractionType": None,
                "description": test_document_type.description,
                "createdAt": test_document_type.created_at.isoformat().replace(
                    "+00:00", "Z"
                ),
                "llmType": None,
            }
        ]

        response = client_test_tenant.get(f"{self.endpoint}/")

        assert response.status_code == HTTPStatus.OK
        assert response.json() == expected_response

    def test_get_type(
        self,
        test_document_type,
        fake_document_type_repository,
        client_test_tenant,
    ):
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
            "createdAt": test_document_type.created_at.isoformat().replace(
                "+00:00", "Z"
            ),
            "llmType": None,
        }

        response = client_test_tenant.get(f"{self.endpoint}/{test_document_type.id.id}")

        assert response.status_code == HTTPStatus.OK
        assert response.json() == expected_response

    def test_get_type__not_found(
        self,
        client_test_tenant,
    ):
        response = client_test_tenant.get(f"{self.endpoint}/qwerty")

        assert response.status_code == HTTPStatus.NOT_FOUND

    def test_delete_document_type__success(
        self,
        test_document_type: DocumentType,
        client_test_tenant,
        fake_document_type_repository,
        document_proxy_mock,
    ):
        fake_document_type_repository.save(test_document_type)
        document_proxy_mock.document_type_has_documents.return_value = False

        response = client_test_tenant.delete(
            f"{self.endpoint}/{test_document_type.id.id}"
        )

        document_type = fake_document_type_repository.find_by_name_for_tenant(
            test_document_type.name.name, test_document_type.tenant.id
        )

        assert response.status_code == HTTPStatus.NO_CONTENT
        assert document_type is None
        document_proxy_mock.document_type_has_documents.assert_called_once_with(
            test_document_type.id.id
        )

    def test_delete_document_type__has_documents__error(
        self,
        test_document_type: DocumentType,
        client_test_tenant,
        fake_document_type_repository,
        document_proxy_mock,
    ):
        fake_document_type_repository.save(test_document_type)
        document_proxy_mock.document_type_has_documents.return_value = True

        response = client_test_tenant.delete(
            f"{self.endpoint}/{test_document_type.id.id}"
        )

        assert response.status_code == HTTPStatus.BAD_REQUEST
        document_proxy_mock.document_type_has_documents.assert_called_once_with(
            test_document_type.id.id
        )

    def test_delete_document_type__not_found(
        self, test_document_type, client_test_tenant
    ):
        response = client_test_tenant.delete(
            f"{self.endpoint}/{test_document_type.id.id}"
        )

        assert response.status_code == HTTPStatus.NOT_FOUND

    def test_get_type__fields_pk_in_response(
        self,
        test_document_type_template_with_field,
        fake_document_type_repository,
        client_test_tenant,
    ):
        field = test_document_type_template_with_field.extractor.fields[0]

        expected_response = {
            "id": test_document_type_template_with_field.id.id,
            "tenantId": test_document_type_template_with_field.tenant.id,
            "documentType": test_document_type_template_with_field.name.name,
            "fields": [
                {
                    "pk": field.code,
                    "name": field.name,
                    "code": field.code,
                    "required": field.required,
                    "order": field.order,
                    "fieldType": field.field_type.value,
                    "documentTypeCode": test_document_type_template_with_field.id.id,
                    "fieldMeta": None,
                    "confidential": field.confidential,
                    "readOnly": field.read_only,
                }
            ],
            "engine": test_document_type_template_with_field.extractor.engine,
            "language": test_document_type_template_with_field.extractor.language,
            "extractionType": "template",
            "createdAt": test_document_type_template_with_field.created_at.isoformat().replace(
                "+00:00", "Z"
            ),
            "description": test_document_type_template_with_field.description,
            "llmType": test_document_type_template_with_field.llm_type,
        }

        fake_document_type_repository.save(test_document_type_template_with_field)

        response = client_test_tenant.get(
            f"{self.endpoint}/{test_document_type_template_with_field.id.id}"
        )

        assert response.status_code == HTTPStatus.OK
        assert response.json() == expected_response

    def update_document_type_llm__success(
        self,
        test_document_type,
        client_test_tenant,
        fake_document_type_repository,
    ):
        fake_document_type_repository.save(test_document_type)
        endpoint = f"{self.endpoint}/{test_document_type.id.id}/llm"
        request = {
            "llmType": "test_llm_type",
        }

        response = client_test_tenant.put(endpoint, json=request)
        document_type = fake_document_type_repository.find_by_name_for_tenant(
            test_document_type.name.name, test_document_type.tenant.id
        )

        expected_response = {
            "id": test_document_type.id.id,
            "tenantId": test_document_type.tenant.id,
            "documentType": test_document_type.name.name,
            "fields": None,
            "engine": None,
            "language": None,
            "extractionType": None,
            "description": test_document_type.description,
            "createdAt": test_document_type.created_at.isoformat().replace(
                "+00:00", "Z"
            ),
            "llmType": request["llmType"],
        }

        assert response.status_code == HTTPStatus.OK
        assert document_type.llm_type == request["llmType"]
        assert response.json() == expected_response

    def test_update_document_type_llm__short_llm_type(
        self,
        test_document_type,
        client_test_tenant,
        fake_document_type_repository,
    ):
        fake_document_type_repository.save(test_document_type)
        endpoint = f"{self.endpoint}/{test_document_type.id.id}/llm"
        request = {
            "llmType": "a",
        }

        response = client_test_tenant.put(endpoint, json=request)

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY

    def test_update_document_type_llm__long_llm_type(
        self,
        test_document_type,
        client_test_tenant,
        fake_document_type_repository,
    ):
        fake_document_type_repository.save(test_document_type)
        endpoint = f"{self.endpoint}/{test_document_type.id.id}/llm"
        request = {
            "llmType": "a" * 101,
        }

        response = client_test_tenant.put(endpoint, json=request)

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY
