import logging

from deps_message_flow.commands.consumer import (
    CommandDispatcher,
    CommandHandlersBuilder,
)
from deps_message_flow.events.subscriber import (
    DomainEventDispatcher,
    DomainEventHandlersBuilder,
)
from deps_message_flow.messaging.consumer import IMessageConsumer
from deps_message_flow.messaging.producer import IMessageProducer

from deps_document_type.constants import (
    BATCH_COMMANDS,
    COMMANDS_QUEUE,
    DOCUMENT_COMMANDS,
    DOCUMENT_TYPE_COMMANDS,
    ENRICHMENT_COMMANDS,
    EVENTS_QUEUE,
    EXTRACTION_COMMANDS,
    EXTRACTOR_AGGREGATE,
    GROUPS_COMMANDS,
    HIGH_SPARROW_COMMANDS,
    OUTPUT_EXPORTING_COMMANDS,
    PARSING_COMMANDS,
    PROTOTYPE_AGGREGATE,
    TEMPLATE_AGGREGATE,
    UNIFIER_COMMANDS,
    WORKFLOW_MANAGER_COMMANDS,
)
from deps_document_type.domain.commands import (
    GetDocumentTypes,
    GetDocumentTypesForTenant,
)
from deps_document_type.domain.model import ExtractorAttached

from .events import (
    ExtractorFieldCreated,
    ExtractorFieldDeleted,
    ExtractorFieldUpdated,
    PrototypeDeleted,
    PrototypeUpdated,
    TemplateDeleted,
)

logger = logging.getLogger(__name__)


def make_message_dispatcher(
    subscriber: IMessageConsumer, producer: IMessageProducer
) -> IMessageConsumer:
    from deps_document_type.messaging.handlers import (  # noqa: WPS433
        attach_extractor_handler,
        extractor_field_created_handler,
        extractor_field_deleted_handler,
        extractor_field_updated_handler,
        get_document_types_for_tenant_handler,
        get_document_types_handler,
        prototype_deleted_handler,
        prototype_updated_handler,
        template_deleted_handler,
    )

    commands_handlers = (
        CommandHandlersBuilder.from_channel(UNIFIER_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(EXTRACTION_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(DOCUMENT_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(WORKFLOW_MANAGER_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(OUTPUT_EXPORTING_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(PARSING_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(ENRICHMENT_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(HIGH_SPARROW_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(GROUPS_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(BATCH_COMMANDS)
        .on_message(GetDocumentTypes, get_document_types_handler)
        .and_from_channel(DOCUMENT_TYPE_COMMANDS)
        .on_message(GetDocumentTypesForTenant, get_document_types_for_tenant_handler)
        .for_queue(COMMANDS_QUEUE)
        .build()
    )

    events_handlers = (
        DomainEventHandlersBuilder.for_aggregate_type(TEMPLATE_AGGREGATE)
        .on_event(TemplateDeleted, template_deleted_handler)
        .and_for_aggregate_type(PROTOTYPE_AGGREGATE)
        .on_event(PrototypeUpdated, prototype_updated_handler)
        .on_event(PrototypeDeleted, prototype_deleted_handler)
        .and_for_aggregate_type(EXTRACTOR_AGGREGATE)
        .on_event(ExtractorAttached, attach_extractor_handler)
        .on_event(ExtractorFieldCreated, extractor_field_created_handler)
        .on_event(ExtractorFieldDeleted, extractor_field_deleted_handler)
        .on_event(ExtractorFieldUpdated, extractor_field_updated_handler)
        .for_queue(EVENTS_QUEUE)
        .build()
    )

    cd = CommandDispatcher(commands_handlers, subscriber, producer)
    cd.initialize()

    ded = DomainEventDispatcher(events_handlers, subscriber)
    ded.initialize()

    logger.info("Start consuming...")

    return subscriber
