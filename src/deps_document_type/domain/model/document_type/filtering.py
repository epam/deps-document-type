from dataclasses import dataclass

__all__ = ["DocumentTypeFiltering"]


@dataclass
class DocumentTypeFiltering:
    ids: set[str] | None = None
