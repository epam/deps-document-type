import contextlib
import logging
from typing import Any

from dependency_injector.wiring import Provide, inject
from deps_message_flow.commands.common import (
    CommandMessageHeaders,
    make_message_for_command,
)
from deps_message_flow.commands.consumer import CommandHandlerReplyBuilder
from deps_message_flow.commands.consumer.command_message import CommandMessage
from deps_message_flow.events.mappers import JsonMapper
from deps_message_flow.events.subscriber.domain_event_envelope import (
    DomainEventEnvelope,
)
from deps_message_flow.messaging.common import IMessage

from deps_document_type.api.auth import get_current_user_tenant
from deps_document_type.application import Application
from deps_document_type.constants import (
    BATCH_COMMANDS_REPLIES,
    DOCUMENT_COMMANDS_REPLIES,
    ENRICHMENT_COMMANDS_REPLIES,
    EXTRACTION_COMMANDS_REPLIES,
    GROUPS_COMMANDS_REPLIES,
    HIGH_SPARROW_COMMANDS_REPLIES,
    OUTPUT_EXPORTING_COMMAND_REPLIES,
    PARSING_COMMAND_REPLIES,
    UNIFIER_COMMANDS_REPLIES,
    WORKFLOW_MANAGER_COMMANDS_REPLIES,
)
from deps_document_type.containers import Containers
from deps_document_type.domain.commands import (
    GetDocumentTypesForTenant,
    GetDocumentTypesForTenantReply,
    GetDocumentTypesReply,
)
from deps_document_type.domain.exceptions import (
    BaseDocumentTypeException,
    NotFoundError,
)
from deps_document_type.domain.model import ExtractionType, ExtractorAttached, FieldType

from .error_logger import error_logger
from .events import ExtractorFieldCreated, ExtractorFieldDeleted, ExtractorFieldUpdated

__all__ = [
    "get_document_types_handler",
    "template_deleted_handler",
    "get_document_types_for_tenant_handler",
    "prototype_updated_handler",
    "prototype_deleted_handler",
    "extractor_field_deleted_handler",
    "extractor_field_updated_handler",
    "extractor_field_created_handler",
    "attach_extractor_handler",
]

logger = logging.getLogger(__name__)
prototype_logger_message: str = "Prototype hasn't been %s. Reason: %s"
prototype_field_logger_message: str = "Prototype field hasn't been %s. Reason: %s"
template_field_logger_message: str = "Template field hasn't been %s. Reason: %s"


@inject
def get_document_types_by_replies_channel(
    replies_channel: str,
    application_service: Application = Provide[Containers.application],
) -> list[dict[str, Any]]:
    replies = {
        UNIFIER_COMMANDS_REPLIES: application_service.get_document_types_for_unifier,
        EXTRACTION_COMMANDS_REPLIES: application_service.get_document_types_for_extraction,
        DOCUMENT_COMMANDS_REPLIES: application_service.get_document_types_for_document_service,
        WORKFLOW_MANAGER_COMMANDS_REPLIES: application_service.get_document_types_for_workflow_service,
        OUTPUT_EXPORTING_COMMAND_REPLIES: application_service.get_document_types_for_output_exporting_service,
        PARSING_COMMAND_REPLIES: application_service.get_document_types_for_parsing_service,
        ENRICHMENT_COMMANDS_REPLIES: application_service.get_document_types_for_enrichment_service,
        GROUPS_COMMANDS_REPLIES: application_service.get_document_types_for_enrichment_service,
        BATCH_COMMANDS_REPLIES: application_service.get_document_types_for_document_service,
        HIGH_SPARROW_COMMANDS_REPLIES: application_service.get_document_types_for_high_sparrow_service,
    }
    if fetch_method := replies.get(replies_channel, None):
        return fetch_method()
    raise BaseDocumentTypeException(
        f"Handler for command GetDocumentTypes with replies channel {replies_channel} not implemented."
    )


@inject
def get_document_types_handler(command_message: CommandMessage) -> list[IMessage]:
    replies_channel = command_message.message.headers.get(
        CommandMessageHeaders.REPLY_TO
    )

    try:
        command_reply = GetDocumentTypesReply(
            get_document_types_by_replies_channel(replies_channel)
        )

        message_reply = make_message_for_command(
            replies_channel,
            JsonMapper().serialize(command_reply),
            command_reply.__class__.__name__,
            "NONE",
        )

        return [CommandHandlerReplyBuilder.with_success(message_reply)]

    except Exception as e:
        command_reply = GetDocumentTypesReply([])
        message_reply = make_message_for_command(
            replies_channel,
            JsonMapper().serialize(command_reply),
            command_reply.__class__.__name__,
            "NONE",
        )

        logger.error(f"Failed to get document types! \n Reason: {e}")

        return [CommandHandlerReplyBuilder.with_failure(message_reply)]


@inject
def get_document_types_for_tenant_handler(
    command_message: CommandMessage[GetDocumentTypesForTenant],
    application_service: Application = Provide[Containers.application],
):
    replies_channel = command_message.message.headers.get(
        CommandMessageHeaders.REPLY_TO
    )
    tenant_id = command_message.command.tenant_id
    try:
        command_reply = GetDocumentTypesForTenantReply(
            application_service.get_document_types_for_additional_services(tenant_id)
        )
        message_reply = make_message_for_command(
            replies_channel,
            JsonMapper().serialize(command_reply),
            command_reply.__class__.__name__,
            "NONE",
        )
        return [CommandHandlerReplyBuilder.with_success(message_reply)]
    except Exception as exc:
        logger.error(f"Failed to get document types: {exc=}")
        message_reply = make_message_for_command(
            replies_channel,
            JsonMapper().serialize(GetDocumentTypesForTenantReply([])),
            GetDocumentTypesForTenantReply.__name__,
            "NONE",
        )
        return [CommandHandlerReplyBuilder.with_failure(message_reply)]


@inject
def template_deleted_handler(
    dee: DomainEventEnvelope,
    application_service: Application = Provide[Containers.application],
) -> None:
    with contextlib.suppress(NotFoundError):
        application_service.delete_document_type(
            document_type_id=dee.event.template_id, tenant_id=dee.event.tenant_id
        )


@error_logger("updated", prototype_logger_message)
@inject
def prototype_updated_handler(
    dee: DomainEventEnvelope,
    application_service: Application = Provide[Containers.application],
):
    application_service.update_document_type_with_prototype(
        prototype_id=dee.event.prototype_id,
        tenant_id=dee.event.tenant_id,
        language=dee.event.language,
        engine=dee.event.engine,
        description=dee.event.description,
    )


@error_logger("deleted", prototype_logger_message)
@inject
def prototype_deleted_handler(
    dee: DomainEventEnvelope,
    application_service: Application = Provide[Containers.application],
):
    application_service.delete_document_type(
        document_type_id=dee.event.prototype_id, tenant_id=dee.event.tenant_id
    )


@inject
def extractor_field_created_handler(
    dee: DomainEventEnvelope[ExtractorFieldCreated],
    app: Application = Provide[Containers.application],
) -> None:
    app.create_document_type_field(
        document_type_id=dee.event.document_type_code,
        tenant_id=get_current_user_tenant(),
        code=dee.event.code,
        name=dee.event.name,
        type_=FieldType(dee.event.field_type),
        required=dee.event.required,
        order=dee.event.order,
        confidential=dee.event.confidential,
        read_only=dee.event.read_only,
        field_data=dee.event.description,
    )


@inject
def extractor_field_updated_handler(
    dee: DomainEventEnvelope[ExtractorFieldUpdated],
    app: Application = Provide[Containers.application],
) -> None:
    app.update_document_type_field(
        document_type_id=dee.event.document_type_code,
        tenant_id=get_current_user_tenant(),
        code=dee.event.code,
        name=dee.event.name,
        type_=FieldType(dee.event.field_type),
        required=dee.event.required,
        order=dee.event.order,
        confidential=dee.event.confidential,
        read_only=dee.event.read_only,
        field_data=dee.event.description,
    )


@inject
def extractor_field_deleted_handler(
    dee: DomainEventEnvelope[ExtractorFieldDeleted],
    app: Application = Provide[Containers.application],
) -> None:
    app.delete_document_type_field(
        document_type_id=dee.event.document_type_code,
        tenant_id=get_current_user_tenant(),
        field_code=dee.event.code,
    )


@inject
def attach_extractor_handler(
    dee: DomainEventEnvelope[ExtractorAttached],
    app: Application = Provide[Containers.application],
) -> None:
    app.attach_extractor(
        document_type_id=dee.event.document_type_id,
        tenant_id=get_current_user_tenant(),
        extraction_type=(
            ExtractionType(dee.event.extraction_type)
            if dee.event.extraction_type is not None
            else ExtractionType.NON
        ),
        language=dee.event.language,
        engine=dee.event.engine,
        description=dee.event.description,
        image_transformations=dee.event.image_transformations,
    )
