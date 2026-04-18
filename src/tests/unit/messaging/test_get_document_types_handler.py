import json

import pytest
from deps_message_flow.commands.common import CommandMessageHeaders

from deps_document_type.constants import (
    ENRICHMENT_COMMANDS_REPLIES,
    HIGH_SPARROW_COMMANDS_REPLIES,
    WORKFLOW_MANAGER_COMMANDS_REPLIES,
)
from deps_document_type.domain.commands import GetDocumentTypesReply
from deps_document_type.domain.model import DocumentType, ExtractionType
from deps_document_type.messaging.handlers import get_document_types_handler

FIRST_ELEMENT = 0


def test_get_document_types_handler__enrichment(
    test_document_type,
    test_extraction_plugin,
    fake_document_type_repository,
    get_document_types_command_message__enrichment,
):
    test_document_type.extraction_plugin = test_extraction_plugin
    fake_document_type_repository.save(test_document_type)

    message = get_document_types_handler(
        get_document_types_command_message__enrichment
    )[FIRST_ELEMENT]

    expected_payload = {
        "document_types": [
            {
                "document_type_id": test_document_type.id.id,
                "tenant_id": test_document_type.tenant.id,
            }
        ]
    }

    assert message.payload == json.dumps(expected_payload).encode()
    assert message.headers["command_destination"] == ENRICHMENT_COMMANDS_REPLIES
    assert message.headers["command_type"] == GetDocumentTypesReply.__name__
    assert message.headers["reply_outcome_type"] == "SUCCESS"


def test_for_high_sparrow(
    get_document_types_command_message,
    application_mock,
):
    get_document_types_command_message.message.headers = {
        CommandMessageHeaders.REPLY_TO: HIGH_SPARROW_COMMANDS_REPLIES,
    }
    application_mock.get_document_types_for_high_sparrow_service.return_value = []
    expected_payload = json.dumps({"document_types": []}).encode()

    messages = get_document_types_handler(get_document_types_command_message)

    application_mock.get_document_types_for_high_sparrow_service.assert_called_once_with()
    message = messages[FIRST_ELEMENT]
    assert message.payload == expected_payload
    assert (
        message.get_required_header(CommandMessageHeaders.DESTINATION)
        == HIGH_SPARROW_COMMANDS_REPLIES
    )
    assert (
        message.get_required_header(CommandMessageHeaders.COMMAND_TYPE)
        == GetDocumentTypesReply.__name__
    )


@pytest.mark.usefixtures("save_document_type_with_prototype")
def test_for_workflow_service__with_prototype_extractor__ok(
    get_document_types_command_message,
    document_type_with_prototype: DocumentType,
):
    get_document_types_command_message.message.headers = {
        CommandMessageHeaders.REPLY_TO: WORKFLOW_MANAGER_COMMANDS_REPLIES,
    }
    expected_payload = json.dumps(
        {
            "document_types": [
                {
                    "document_type_id": document_type_with_prototype.id(),
                    "tenant_id": document_type_with_prototype.tenant.id,
                    "image_transformations": document_type_with_prototype.extractor.image_transformations,
                    "extraction_type": document_type_with_prototype.extractor.extraction_type,
                    "llm_type": document_type_with_prototype.llm_type,
                    "engine": document_type_with_prototype.engine,
                }
            ],
        },
    ).encode()

    messages = get_document_types_handler(get_document_types_command_message)

    message = messages[FIRST_ELEMENT]
    assert message.payload == expected_payload
    assert (
        message.get_required_header(CommandMessageHeaders.DESTINATION)
        == WORKFLOW_MANAGER_COMMANDS_REPLIES
    )
    assert (
        message.get_required_header(CommandMessageHeaders.COMMAND_TYPE)
        == GetDocumentTypesReply.__name__
    )


@pytest.mark.usefixtures("save_test_document_type")
def test_for_workflow_service__with_empty_extractor__ok(
    get_document_types_command_message,
    test_document_type: DocumentType,
):
    get_document_types_command_message.message.headers = {
        CommandMessageHeaders.REPLY_TO: WORKFLOW_MANAGER_COMMANDS_REPLIES,
    }
    expected_payload = json.dumps(
        {
            "document_types": [
                {
                    "document_type_id": test_document_type.id(),
                    "tenant_id": test_document_type.tenant.id,
                    "image_transformations": test_document_type.extractor.image_transformations,
                    "extraction_type": ExtractionType.NON,
                    "llm_type": test_document_type.llm_type,
                    "engine": test_document_type.engine,
                }
            ],
        },
    ).encode()

    messages = get_document_types_handler(get_document_types_command_message)

    message = messages[FIRST_ELEMENT]
    assert message.payload == expected_payload
