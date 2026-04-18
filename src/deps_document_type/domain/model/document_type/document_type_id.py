from uuid import uuid4

from ...guards import Guard, ImmutableCheck

__all__ = ["DocumentTypeId"]


class DocumentTypeId:
    id = Guard[str](str, ImmutableCheck())

    def __init__(self, id_: str | None = None) -> None:
        self.id = id_ if id_ is not None else uuid4().hex

    def __call__(self) -> str:
        return self.id

    def __repr__(self) -> str:
        return self.id

    def __str__(self) -> str:
        return self.id

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DocumentTypeId):
            raise ValueError("Cannot compare objects with different types.")

        return self.id == other.id
