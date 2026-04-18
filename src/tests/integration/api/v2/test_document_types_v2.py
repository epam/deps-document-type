from http import HTTPStatus

from deps_document_type.constants import BASE_API_PREFIX, V2_PREFIX


class TestDocumentTypeAPIV2:
    endpoint = BASE_API_PREFIX + V2_PREFIX + "/types"

    def test_get_types_by_tenant(self, client):
        check_key_response_value = "result"

        response = client.get(self.endpoint)
        response_json = response.json()

        assert response.status_code == HTTPStatus.OK
        assert check_key_response_value in response_json
        assert isinstance(response_json[check_key_response_value], list)

    def test_get_or_create_document_type(self, client):
        test_document_type_name = "test_document_type"

        response = client.get(f"{self.endpoint}/{test_document_type_name}")
        response_json = response.json()

        assert response.status_code == HTTPStatus.OK
        assert response_json["documentType"] == test_document_type_name
