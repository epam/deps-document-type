from dataclasses import dataclass

from deps_message_flow.events.common import DomainEvent

from .extraction_type import ExtractionType

__all__ = [
    "DocumentTypeCreated",
    "DocumentTypeDeleted",
    "DocumentTypeUpdated",
    "UnifierPluginAttached",
    "ParsingPluginAttached",
    "ExtractorAttached",
]


@dataclass
class DocumentTypeCreated(DomainEvent):
    document_type: str
    tenant: str
    name: str


@dataclass
class DocumentTypeDeleted(DomainEvent):
    document_type: str
    tenant: str


@dataclass
class DocumentTypeUpdated(DomainEvent):
    document_type: str
    tenant: str
    llm_type: str | None = None
    engine: str | None = None


@dataclass
class UnifierPluginAttached(DomainEvent):
    document_type: str
    command_channel: str


@dataclass
class ParsingPluginAttached(DomainEvent):
    document_type: str
    command_channel: str


@dataclass
class ExtractorAttached(DomainEvent):
    document_type_id: str
    extraction_type: ExtractionType
    language: str | None = None
    engine: str | None = None
    description: str | None = None
    image_transformations: list[str] | None = None
