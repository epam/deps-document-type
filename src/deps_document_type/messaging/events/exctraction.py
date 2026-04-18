from dataclasses import dataclass
from typing import Any

from deps_message_flow.events.common import DomainEvent

__all__ = ["ExtractorFieldCreated", "ExtractorFieldUpdated", "ExtractorFieldDeleted"]


@dataclass
class ExtractorFieldCreated(DomainEvent):
    code: str
    name: str
    document_type_code: str

    extractor_type: str
    field_type: str

    required: bool
    order: int | None
    confidential: bool
    read_only: bool

    description: dict[str, Any] | None


@dataclass
class ExtractorFieldUpdated(ExtractorFieldCreated):
    pass


@dataclass
class ExtractorFieldDeleted(DomainEvent):
    code: str
    document_type_code: str
    extractor_type: str
