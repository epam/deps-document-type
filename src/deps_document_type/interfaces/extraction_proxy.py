from abc import ABC, abstractmethod

from deps_document_type.domain.model import ExtractionFieldData

__all__ = ["IExtractionProxy"]


class IExtractionProxy(ABC):
    @abstractmethod
    def get_all_extraction_fields(self) -> list[ExtractionFieldData]:
        pass
