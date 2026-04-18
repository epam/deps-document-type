from ...guards import FormatCheck, Guard, ImmutableCheck

__all__ = ["DocumentTypeName"]


class DocumentTypeName:
    name = Guard[str](
        str,
        ImmutableCheck(),
        FormatCheck(r"^(?![- ]+)(?!.*[- ]+$)[\w-]+( [\w-]+)*$"),
    )

    def __init__(self, name: str) -> None:
        self.name = name

    def __repr__(self) -> str:
        return self.name

    def __str__(self) -> str:
        return self.name

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DocumentTypeName):
            raise ValueError("Cannot compare objects with different types.")

        return self.name == other.name
