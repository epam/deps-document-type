import re
from collections.abc import Sized
from typing import Any, Protocol, Type, TypeVar

from deps_document_type.domain.exceptions import IllegalArgument
from deps_document_type.domain.guards.attribute_name import AttributeName

T = TypeVar("T", contravariant=True)


class Check(Protocol[T]):
    def is_correct(
        self, domain_obj: Any, value: T, attribute_name: AttributeName
    ) -> None: ...


class NoneCheck:
    def is_correct(
        self, domain_obj: Any, value: T, attribute_name: AttributeName
    ) -> None:
        if value is None:
            raise IllegalArgument(
                f"Attribute {attribute_name.public} for {domain_obj.__class__.__name__} object should be provided."
            )


class TypeCheck:
    def __init__(self, type_: Type[T]) -> None:
        self._type = type_

    def is_correct(
        self, domain_obj: Any, value: T, attribute_name: AttributeName
    ) -> None:
        if not isinstance(value, self._type):
            raise IllegalArgument(
                f"Attribute {attribute_name.public} for {domain_obj.__class__.__name__} object should be {self._type.__name__}."
            )


class ImmutableCheck:
    def is_correct(
        self, domain_obj: Any, value: T, attribute_name: AttributeName
    ) -> None:
        if (
            hasattr(domain_obj, attribute_name.private)
            and getattr(domain_obj, attribute_name.private) is not None
        ):
            raise IllegalArgument(
                f"Attribute {attribute_name.public} for {domain_obj.__class__.__name__} object cannot be changed."
            )


class FormatCheck:
    def __init__(self, pattern: str) -> None:
        self._pattern = pattern

    def is_correct(
        self, domain_obj: Any, value: str, attribute_name: AttributeName
    ) -> None:
        if not re.fullmatch(self._pattern, value):
            raise IllegalArgument(
                (
                    "Attribute {0} for {1} object should not contain special symbols.".format(
                        attribute_name.public, domain_obj.__class__.__name__
                    )
                )
            )


class LengthCheck:
    def __init__(
        self,
        *,
        max_length: int,
        min_length: int = 0,
    ) -> None:
        self._min_length = min_length
        self._max_length = max_length

    def is_correct(
        self, domain_obj: Any, value: Sized, attribute_name: AttributeName
    ) -> None:
        value_len = len(value)
        if value_len < self._min_length or value_len > self._max_length:
            raise IllegalArgument(
                "Value length of attribute {0} for {1} object should be from {2} to {3}.".format(
                    attribute_name.public,
                    domain_obj.__class__.__name__,
                    self._min_length,
                    self._max_length,
                )
            )


class RangeCheck(Check):
    def __init__(
        self,
        min_value: int | float | None = None,
        max_value: int | float | None = None,
    ) -> None:
        self._min_value = min_value
        self._max_value = max_value

    def is_correct(
        self, domain_obj: Any, value: int | float, attribute_name: AttributeName
    ) -> None:
        if self._min_value is not None and value < self._min_value:
            raise IllegalArgument(
                f"Attribute {attribute_name.public} for {domain_obj.__class__.__name__} "
                f"object should be larger than {self._min_value}.",
            )
        if self._max_value is not None and value > self._max_value:
            raise IllegalArgument(
                f"Attribute {attribute_name.public} for {domain_obj.__class__.__name__} "
                f"object should be smaller than {self._max_value}.",
            )
