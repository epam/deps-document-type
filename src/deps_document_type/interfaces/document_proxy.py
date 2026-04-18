from abc import ABC, abstractmethod

__all__ = ["IDocumentProxy"]


class IDocumentProxy(ABC):
    @abstractmethod
    def document_type_has_documents(self, document_type_id: str) -> bool:
        pass
