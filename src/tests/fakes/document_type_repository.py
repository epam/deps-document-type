from copy import deepcopy
from typing import Any

from deps_document_type.domain.exceptions import NotFoundError
from deps_document_type.domain.model import (
    DocumentType,
    DocumentTypeFiltering,
    ExtractionType,
    IDocumentTypeRepository,
)


class FakeDocumentTypeRepository(IDocumentTypeRepository):
    def __init__(self) -> None:
        self._db: dict[str, Any] = {}

    def find_by_name_for_tenant(
        self, document_type_name: str, tenant: str
    ) -> DocumentType | None:
        if (tenant_document_types := self._db.get(tenant)) is not None:
            return tenant_document_types.get(document_type_name)

        return None

    def find_by_id_for_tenant(self, document_type_id: str, tenant: str) -> DocumentType:
        if (tenant_document_types := self._db.get(tenant)) is not None:
            for document_type in tenant_document_types.values():
                if document_type.id.id == document_type_id:
                    return document_type

        raise NotFoundError(f"Document type with id {document_type_id} not found.")

    def get_all(self, filtering: DocumentTypeFiltering | None = None):
        all_document_types = []

        for name_to_type_mapping in self._db.values():
            all_document_types.extend(name_to_type_mapping.values())

        if filtering:
            all_document_types = self._apply_filtering(all_document_types, filtering)

        return all_document_types

    def find_by_tenant(
        self, tenant_id: str, extraction_type: ExtractionType | None = None
    ) -> list[DocumentType]:
        if (tenant_document_types := self._db.get(tenant_id)) is not None:
            if extraction_type == ExtractionType.PLUGIN:
                result = [
                    type_
                    for _, type_ in tenant_document_types.items()
                    if type_.extraction_plugin
                ]
            elif extraction_type == ExtractionType.TEMPLATE:
                result = [
                    type_
                    for _, type_ in tenant_document_types.items()
                    if type_.template
                ]
            elif extraction_type == ExtractionType.PROTOTYPE:
                result = [
                    type_
                    for _, type_ in tenant_document_types.items()
                    if type_.prototype
                ]
            else:
                result = [type_ for _, type_ in tenant_document_types.items()]

            return sorted(result, key=lambda dt: dt.created_at, reverse=True)
        return []

    def save(self, document_type: DocumentType) -> None:
        document_type = deepcopy(document_type)
        document_type.events.clear()
        if (tenant := self._db.get(document_type.tenant.id)) is None:
            self._db[document_type.tenant.id] = {document_type.name.name: document_type}
        else:
            tenant[document_type.name.name] = document_type

    def save_all(self, document_types: list[DocumentType]) -> None:
        for dt in document_types:
            self.save(dt)

    def delete(self, document_type: DocumentType) -> None:
        if (tenant := self._db.get(document_type.tenant.id)) is not None:
            for key, type_ in list(tenant.items()):
                if type_ == document_type:
                    tenant.pop(type_.name.name)
        document_type.delete()

    def _apply_filtering(
        self, document_types: list[DocumentType], filtering: DocumentTypeFiltering
    ) -> list[DocumentType]:
        if filtering.ids:
            document_types = [dt for dt in document_types if dt.id() in filtering.ids]

        return document_types
