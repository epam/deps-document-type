from .document_type import DocumentType
from .document_type_id import DocumentTypeId
from .events import DocumentTypeCreated
from .extractor import ExtractorFactory
from .name import DocumentTypeName
from .tenant import Tenant

__all__ = ["DocumentTypeBuilder"]


class DocumentTypeBuilder:
    def __init__(self, name: str) -> None:
        self._name = DocumentTypeName(name)

        self._description: str | None = None
        self._dt_id: DocumentTypeId | None = None
        self._tenant: Tenant | None = None

    @classmethod
    def with_name(cls, name: str) -> "DocumentTypeBuilder":
        return cls(name)

    def with_id(self, document_type_id: str | None) -> "DocumentTypeBuilder":
        self._dt_id = DocumentTypeId(document_type_id)

        return self

    def with_description(self, description: str) -> "DocumentTypeBuilder":
        self._description = description

        return self

    def for_tenant(self, tenant_id: str) -> "DocumentTypeBuilder":
        self._tenant = Tenant(tenant_id)

        return self

    def build(self) -> DocumentType:
        if self._dt_id is None:
            self._dt_id = DocumentTypeId()

        return DocumentType(
            id_=self._dt_id,
            name=self._name,
            tenant=self._tenant,
            description=self._description,
            events=self._make_events(),
            extractor=ExtractorFactory.make_empty_extractor(),
        )

    def _make_events(self) -> list[DocumentTypeCreated]:
        return [
            DocumentTypeCreated(
                document_type=self._dt_id(),
                tenant=self._tenant.id,
                name=self._name.name,
            )
        ]
