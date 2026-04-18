from dataclasses import dataclass

from deps_message_flow.events.common import DomainEvent

__all__ = ["TemplateDeleted"]


@dataclass
class TemplateDeleted(DomainEvent):
    template_id: str
    tenant_id: str
