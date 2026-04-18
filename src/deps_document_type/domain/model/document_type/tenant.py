from ...guards import Guard, ImmutableCheck

__all__ = ["Tenant"]


class Tenant:
    id = Guard[str](str, ImmutableCheck())

    def __init__(self, id_: str) -> None:
        self.id = id_

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Tenant):
            raise ValueError("Cannot compare objects with different types.")

        return self.id == other.id
