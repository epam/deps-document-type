from typing_extensions import TypedDict

from ...char_type import CharType
from ...field_type import FieldType

__all__ = [
    "FieldData",
    "StringFieldData",
    "EnumFieldData",
    "DateFieldData",
    "DictFieldData",
    "TableColumnData",
    "TableFieldData",
    "ListFieldData",
]


class FieldData(TypedDict, total=False):
    pass


class StringFieldData(FieldData):
    char_type: CharType | None
    char_whitelist: str | None
    char_blacklist: str | None
    display_char_limit: int | None


class EnumFieldData(FieldData):
    options: list[str]


class DateFieldData(FieldData):
    format: str
    display_char_limit: int | None


class DictFieldData(FieldData):
    key_type: FieldType
    value_type: FieldType
    key_data: FieldData | None
    value_data: FieldData | None


class TableColumnData(FieldData):
    title: str
    column_type: FieldType
    column_data: FieldData | None


class TableFieldData(FieldData):
    columns: list[TableColumnData]


class ListFieldData(FieldData):
    base_type: FieldType
    base_type_data: FieldData | None
