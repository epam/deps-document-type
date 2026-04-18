import random
import uuid
from unittest.mock import MagicMock, patch

import pytest

from deps_document_type.domain.exceptions import DocumentTypeHasDocuments, NotFoundError
from deps_document_type.domain.model import DocumentType, DocumentTypeUpdated
from deps_document_type.shared.serializers import SerializedField
from tests.data.extraction_responses import get_all_extraction_fields_dict

FIRST_ELEMENT = 0


def test_find_document_types_by_tenant(
    application,
    fake_document_type_repository,
    test_document_type,
):
    fake_document_type_repository.save(test_document_type)
    test_result = application.find_document_types_by_tenant(
        tenant_id=test_document_type.tenant.id
    )

    assert len(test_result) == 1
    assert test_document_type == test_result[0]


def test_find_document_types_empty_tenant(application):
    test_result = application.find_document_types_by_tenant(tenant_id=None)

    assert test_result == []


def test__get_document_types_for_unifier(
    application,
    fake_document_type_repository,
    test_document_type,
    test_unifier_plugin,
):
    test_document_type.unifier_plugin = test_unifier_plugin
    fake_document_type_repository.save(test_document_type)

    expected_result = [
        {
            "document_type": test_document_type.id.id,
            "tenant": test_document_type.tenant.id,
            "command_channel": test_document_type.unifier_plugin.command_channel,
        },
    ]

    result = application.get_document_types_for_unifier()

    assert result == expected_result


def test__get_document_types_for_extraction(
    application,
    fake_document_type_repository,
    test_document_type,
    test_extraction_plugin,
):
    test_document_type.extraction_plugin = test_extraction_plugin
    fake_document_type_repository.save(test_document_type)

    expected_result = [
        {
            "document_type_id": test_document_type.id.id,
            "tenant_id": test_document_type.tenant.id,
            "name": test_document_type.name.name,
            "extraction_type": test_document_type.extraction_type,
        },
    ]

    result = application.get_document_types_for_extraction()

    assert result == expected_result


def test_get_document_types_for_parsing__ok(
    application, fake_document_type_repository, test_document_type, test_parsing_plugin
):
    test_document_type.parsing_plugin = test_parsing_plugin
    fake_document_type_repository.save(test_document_type)

    expected_result = [
        {
            "document_type_id": test_document_type.id.id,
            "tenant_id": test_document_type.tenant.id,
            "command_channel": test_document_type.parsing_plugin.command_channel,
        },
    ]

    result = application.get_document_types_for_parsing_service()

    assert result == expected_result


def test_get_document_types_for_undefined_service(
    application,
    fake_document_type_repository,
    test_document_type,
    test_extraction_plugin,
):
    test_document_type.extraction_plugin = test_extraction_plugin
    fake_document_type_repository.save(test_document_type)
    result = application.get_document_types_for_additional_services(
        test_document_type.tenant.id
    )
    assert result == [
        {
            "id": test_document_type.id.id,
            "tenant_id": test_document_type.tenant.id,
            "name": test_document_type.name.name,
            "extraction_type": test_document_type.extraction_type,
            "created_at": test_document_type.created_at.isoformat().replace(
                "+00:00", "Z"
            ),
            "description": test_document_type.description,
        }
    ]


def test_find_document_type_by_id__success(
    application,
    fake_document_type_repository,
    test_document_type,
):
    fake_document_type_repository.save(test_document_type)

    document_type = application.find_document_type_by_id_for_tenant(
        document_type_id=test_document_type.id.id,
        tenant=test_document_type.tenant.id,
    )

    assert test_document_type == document_type


def test_find_document_type_by_id__not_found(application, test_document_type):
    with pytest.raises(NotFoundError):
        application.find_document_type_by_id_for_tenant(
            document_type_id=test_document_type.id.id,
            tenant=test_document_type.tenant.id,
        )


def test_delete_document_type__success(
    document_proxy_mock,
    application,
    fake_document_type_repository,
    test_document_type: DocumentType,
):
    fake_document_type_repository.save(test_document_type)
    document_proxy_mock.document_type_has_documents.return_value = False
    application._document_proxy = document_proxy_mock

    application.delete_document_type(
        test_document_type.id.id, test_document_type.tenant.id
    )
    remained_types = fake_document_type_repository.get_all()

    assert len(remained_types) == 0
    document_proxy_mock.document_type_has_documents.assert_called_once_with(
        test_document_type.id.id
    )


def test_delete_document_type__has_documents__error(
    application,
    fake_document_type_repository,
    document_proxy_mock,
    test_document_type: DocumentType,
):
    fake_document_type_repository.save(test_document_type)
    document_proxy_mock.document_type_has_documents.return_value = True
    application._document_proxy = document_proxy_mock

    with pytest.raises(DocumentTypeHasDocuments):
        application.delete_document_type(
            test_document_type.id.id, test_document_type.tenant.id
        )

    remained_types = fake_document_type_repository.get_all()

    assert len(remained_types) == 1
    document_proxy_mock.document_type_has_documents.assert_called_once_with(
        test_document_type.id.id
    )


def test_delete_document_type__not_found(
    application, fake_document_type_repository, test_document_type
):
    with pytest.raises(NotFoundError):
        application.delete_document_type(
            test_document_type.id.id, test_document_type.tenant.id
        )


def test_get_document_types_for_document_service(
    application,
    fake_document_type_repository,
    test_document_type,
    test_extraction_plugin,
):
    test_document_type.extraction_plugin = test_extraction_plugin
    fake_document_type_repository.save(test_document_type)

    expected_result = [
        {
            "document_type": test_document_type.id.id,
            "tenant": test_document_type.tenant.id,
            "name": test_document_type.name.name,
        },
    ]

    result = application.get_document_types_for_document_service()

    assert result == expected_result


def test_get_document_types_for_enrichment_service(
    application,
    fake_document_type_repository,
    test_document_type,
    test_extraction_plugin,
):
    test_document_type.extraction_plugin = test_extraction_plugin
    fake_document_type_repository.save(test_document_type)

    result = application.get_document_types_for_enrichment_service()

    assert result[0]["document_type_id"] == test_document_type.id.id
    assert result[0]["tenant_id"] == test_document_type.tenant.id


def test_get_document_types_for_high_sparrow_service__ok(
    test_document_type_prototype_with_field,
    fake_document_type_repository,
    application,
):
    fake_document_type_repository.save(test_document_type_prototype_with_field)
    fields = test_document_type_prototype_with_field.extractor.fields

    result = application.get_document_types_for_high_sparrow_service()

    got_type = result[FIRST_ELEMENT]
    assert got_type["document_type_id"] == test_document_type_prototype_with_field.id.id
    assert got_type["tenant_id"] == test_document_type_prototype_with_field.tenant.id
    assert got_type["fields"] == [SerializedField.from_model(f).dict() for f in fields]


def test_associate_document_type_with_llm__ok(
    application,
    fake_document_type_repository,
    domain_event_publisher,
    test_document_type: DocumentType,
    test_llm,
):
    fake_document_type_repository.save(test_document_type)

    application.associate_document_type_with_llm(
        document_type_id=test_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        llm_type=test_llm,
    )

    document_type = application.find_document_type_by_id_for_tenant(
        document_type_id=test_document_type.id.id,
        tenant=test_document_type.tenant.id,
    )
    [sent_event] = domain_event_publisher.published_events
    assert document_type.llm_type == test_llm
    assert sent_event == DocumentTypeUpdated(
        document_type=test_document_type.id(),
        tenant=test_document_type.tenant.id,
        llm_type=test_llm,
        engine=test_document_type.engine,
    )


def test_initialize_application__ok(
    fake_document_type_repository,
    extraction_proxy,
    application,
    test_document_types,
):
    test_document_types = list(test_document_types)
    document_type_ids = [doc_type.id() for doc_type in test_document_types]

    for field in get_all_extraction_fields_dict:
        field["code"] = uuid.uuid4().hex
        field["document_type_id"] = random.choice(document_type_ids)

    assert all((not bool(doc_type.fields) for doc_type in test_document_types))

    fake_document_type_repository.save_all(test_document_types)

    with patch.object(extraction_proxy._session, "get") as mocked:
        mock_response = MagicMock()
        mock_response.json.return_value = get_all_extraction_fields_dict
        mock_response.status_code = 200
        mocked.return_value = mock_response
        application.initialize()

        saved_document_types = fake_document_type_repository.get_all()

        field_counter = 0
        for doc_type in saved_document_types:
            assert doc_type.fields
            field_counter += len(doc_type.fields)

        assert field_counter == len(get_all_extraction_fields_dict)


def test_initialize_application__extraction_service_unavailable__no_exceptions(
    fake_document_type_repository,
    extraction_proxy,
    application,
    test_document_types,
):
    test_document_types = list(test_document_types)

    assert all((not bool(doc_type.fields) for doc_type in test_document_types))

    fake_document_type_repository.save_all(test_document_types)

    with patch.object(extraction_proxy._session, "get") as mocked:
        mock_response = MagicMock()
        mock_response.ok = False
        mocked.return_value = mock_response

        application.initialize()

        saved_document_types = fake_document_type_repository.get_all()

        assert all((not bool(doc_type.fields) for doc_type in saved_document_types))
