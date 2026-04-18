from uuid import uuid4

import pytest
from deps_message_flow.commands.common import CommandMessageHeaders
from deps_message_flow.commands.consumer import CommandMessage
from deps_message_flow.events.subscriber.domain_event_envelope import (
    DomainEventEnvelope,
)

from deps_document_type.constants import ENRICHMENT_COMMANDS_REPLIES


@pytest.fixture
def prototype_id():
    return uuid4().hex


@pytest.fixture
def prototype_updated_envelope(mocker, prototype_id, test_tenant, faker):
    dee = mocker.Mock(DomainEventEnvelope)
    dee.event.prototype_id = prototype_id
    dee.event.tenant_id = test_tenant.id
    dee.event.description = faker.sentence()
    dee.event.engine = faker.word()
    dee.event.language = faker.word()

    return dee


@pytest.fixture
def prototype_deleted_envelope(mocker, prototype_id, test_tenant):
    dee = mocker.Mock(DomainEventEnvelope)
    dee.event.prototype_id = prototype_id
    dee.event.tenant_id = test_tenant.id

    return dee


@pytest.fixture
def get_document_types_command_message__enrichment(mocker):
    cm = mocker.Mock(CommandMessage)
    cm.message.headers = {CommandMessageHeaders.REPLY_TO: ENRICHMENT_COMMANDS_REPLIES}

    return cm


@pytest.fixture
def get_document_types_command_message(mocker):
    cm = mocker.Mock(CommandMessage)

    return cm


@pytest.fixture
def save_document_type_with_prototype(
    fake_document_type_repository, document_type_with_prototype
) -> None:
    fake_document_type_repository.save(document_type_with_prototype)


@pytest.fixture
def save_test_document_type(fake_document_type_repository, test_document_type) -> None:
    fake_document_type_repository.save(test_document_type)
