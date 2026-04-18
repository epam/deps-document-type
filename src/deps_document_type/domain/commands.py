from dataclasses import dataclass
from typing import Dict, List

from deps_message_flow.commands.common import Command

__all__ = [
    "GetDocumentTypes",
    "GetDocumentTypesReply",
    "GetDocumentTypesForTenant",
    "GetDocumentTypesForTenantReply",
]


class GetDocumentTypes(Command):
    pass  # noqa: WPS604


@dataclass
class GetDocumentTypesReply(Command):
    document_types: List[Dict[str, str]]


@dataclass
class GetDocumentTypesForTenant(Command):
    tenant_id: str


@dataclass
class GetDocumentTypesForTenantReply(Command):
    document_types: List[Dict[str, str]]
