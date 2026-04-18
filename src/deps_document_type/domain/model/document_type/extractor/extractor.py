from typing import Any

from ....exceptions import FieldAlreadyExistsError, FieldNotFoundError, IllegalArgument
from ....guards import Guard, ImmutableCheck
from ..document_type_id import DocumentTypeId
from ..extraction_type import ExtractionType
from ..field_type import FieldType
from .field import Field, FieldData

__all__ = ["Extractor"]

TEvent = Any


class Extractor:
    _type = Guard[ExtractionType](ExtractionType, ImmutableCheck())
    engine = Guard[str](str, ImmutableCheck())
    language = Guard[str](str, ImmutableCheck())
    field_mapping = Guard[dict[str, Field]](dict, ImmutableCheck())
    command_channel = Guard[str](str, ImmutableCheck())
    image_transformations = Guard[list[str]](list, ImmutableCheck())

    def __init__(
        self,
        type_: ExtractionType,
        engine: str | None,
        language: str | None,
        fields: list[Field],
        command_channel: str | None = None,
        image_transformations: list[str] | None = None,
        *,
        events: list[TEvent] | None = None,
    ) -> None:
        self._type = type_
        self.field_mapping = {field.code: field for field in fields}

        if language:
            self.language = language
        if engine:
            self.engine = engine
        if command_channel is not None:
            self.command_channel = command_channel
        if image_transformations is not None:
            self.image_transformations = image_transformations

        self._events = events or []
        self._validate_parameters_consistency()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.extraction_type == other.extraction_type
            and self.language == other.language
            and self.engine == other.engine
            and self.command_channel == other.command_channel
            and self.image_transformations == other.image_transformations
            and self._compare_fields(other.fields)
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"type_={self._type}, "
            f"language={self.language}, "
            f"engine={self.engine}, "
            f"fields={self.fields}, "
            f"command_channel={self.command_channel}, "
            f"image_transformations={self.image_transformations})"
        )

    @property
    def events(self) -> list[TEvent]:
        return self._events  # type: ignore

    @property
    def fields(self) -> list[Field]:
        return list(self.field_mapping.values())

    @fields.deleter
    def fields(self) -> None:
        self.field_mapping.clear()

    @property
    def extraction_type(self) -> ExtractionType | None:
        return None if self._type == ExtractionType.NON else self._type

    def add_field(
        self,
        document_type_id: DocumentTypeId,
        code: str,
        name: str,
        type_: FieldType,
        field_data: FieldData | None,
        required: bool,
        confidential: bool,
        read_only: bool,
        order: int = 0,
    ) -> Field:
        if self.find_field_by_code(code):
            raise FieldAlreadyExistsError(code=code)

        field = Field(
            code=code,
            document_type_id=document_type_id,
            name=name,
            field_type=type_,
            field_data=field_data,
            required=required,
            order=order,
            confidential=confidential,
            read_only=read_only,
        )
        self.field_mapping[code] = field

        return field

    def update_field(
        self,
        code: str,
        name: str,
        type_: FieldType,
        field_data: FieldData | None,
        required: bool,
        order: int,
        confidential: bool,
        read_only: bool,
    ) -> Field:
        if field := self.find_field_by_code(code):
            new_field = field.create_updated(
                name=name,
                type_=type_,
                field_data=field_data,
                required=required,
                order=order,
                confidential=confidential,
                read_only=read_only,
            )
            self.field_mapping[code] = new_field

            return new_field

        raise FieldNotFoundError(code=code)

    def delete_field(self, code: str) -> None:
        field = self.find_field_by_code(code)

        if not field:
            raise FieldNotFoundError(code=code)

        del self.field_mapping[code]

    def clear_fields(self) -> None:
        self.field_mapping.clear()

    def find_field_by_code(self, code: str) -> Field | None:
        return self.field_mapping.get(code)

    def has_field_with_code(self, code: str) -> bool:
        return code in self.field_mapping

    def create_updated(
        self,
        language: str | None = None,
        engine: str | None = None,
        command_channel: str | None = None,
        image_transformations: list[str] | None = None,
    ) -> "Extractor":
        return self.__class__(
            type_=self._type,
            language=language or self.language,
            engine=engine or self.engine,
            command_channel=command_channel or self.command_channel,
            image_transformations=image_transformations or self.image_transformations,
            fields=self.fields,
        )

    def _compare_fields(self, fields: list[Field]) -> bool:
        if len(self.fields) != len(fields):
            return False

        first_field_list = sorted(self.fields, key=lambda _field: _field.code)
        second_field_list = sorted(fields, key=lambda _field: _field.code)

        for first_field, second_field in zip(first_field_list, second_field_list):
            if first_field != second_field:
                return False

        return True

    def _validate_parameters_consistency(self) -> None:
        if (
            self.command_channel is not None or self.image_transformations is not None
        ) and self._type != ExtractionType.PLUGIN:
            raise IllegalArgument(
                "Command channel and image transformations are only allowed for plugin extractors.",
            )
