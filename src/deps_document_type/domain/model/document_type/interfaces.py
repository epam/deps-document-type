import abc

from .document_type import DocumentType
from .extraction_type import ExtractionType
from .filtering import DocumentTypeFiltering

__all__ = ["IDocumentTypeRepository"]


class IDocumentTypeRepository(abc.ABC):
    @abc.abstractmethod
    def find_by_name_for_tenant(
        self, document_type_name: str, tenant: str
    ) -> DocumentType | None:
        pass

    @abc.abstractmethod
    def find_by_id_for_tenant(self, document_type_id: str, tenant: str) -> DocumentType:
        pass

    @abc.abstractmethod
    def get_all(
        self, filtering: DocumentTypeFiltering | None = None
    ) -> list[DocumentType]:
        pass

    @abc.abstractmethod
    def find_by_tenant(
        self, tenant_id: str, extraction_type: ExtractionType | None = None
    ) -> list[DocumentType]:
        pass

    @abc.abstractmethod
    def save(self, document_type: DocumentType) -> None:
        pass

    @abc.abstractmethod
    def save_all(self, document_types: list[DocumentType]) -> None:
        pass

    @abc.abstractmethod
    def delete(self, document_type: DocumentType) -> None:
        pass
