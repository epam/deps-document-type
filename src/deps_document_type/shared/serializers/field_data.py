from pydantic import Field

from deps_document_type.domain.model import CharType, FieldType
from deps_document_type.domain.model.document_type.extractor.field.data import (
    DateFieldData,
    DictFieldData,
    EnumFieldData,
    ListFieldData,
    StringFieldData,
    TableColumnData,
    TableFieldData,
)

from .configured_base_serializer import ConfiguredBaseSerializer

__all__ = [
    "SerializedStringFieldData",
    "SerializedEnumFieldData",
    "SerializedDictFieldData",
    "SerializedTableColumnData",
    "SerializedTableFieldData",
    "SerializedListFieldData",
    "SerializedFieldData",
    "SerializedDateFieldData",
]


class SerializedStringFieldData(ConfiguredBaseSerializer):
    char_type: CharType | None = Field(None, alias="charType")
    char_whitelist: str | None = Field(None, alias="charWhitelist")
    char_blacklist: str | None = Field(None, alias="charBlacklist")
    display_char_limit: int | None = Field(None, alias="displayCharLimit")

    def to_model(self) -> StringFieldData:
        return {
            "char_type": self.char_type,
            "char_whitelist": self.char_whitelist,
            "char_blacklist": self.char_blacklist,
            "display_char_limit": self.display_char_limit,
        }


class SerializedEnumFieldData(ConfiguredBaseSerializer):
    options: list[str]

    def to_model(self) -> EnumFieldData:
        return {"options": self.options}


class SerializedDateFieldData(ConfiguredBaseSerializer):
    format: str
    display_char_limit: int | None = Field(None, alias="displayCharLimit")

    def to_model(self) -> DateFieldData:
        return {
            "format": self.format,
            "display_char_limit": self.display_char_limit,
        }


SerializedKeyFieldData = SerializedEnumFieldData | SerializedStringFieldData
SerializedValueFieldData = SerializedEnumFieldData | SerializedStringFieldData


class SerializedDictFieldData(ConfiguredBaseSerializer):
    key_type: FieldType = Field(alias="keyType")
    value_type: FieldType = Field(alias="valueType")
    key_data: SerializedKeyFieldData | None = Field(None, alias="keyMeta")
    value_data: SerializedValueFieldData | None = Field(None, alias="valueMeta")

    def to_model(self) -> DictFieldData:
        return {
            "key_type": self.key_type,
            "value_type": self.value_type,
            "key_data": self.key_data.to_model() if self.key_data else None,
            "value_data": self.value_data.to_model() if self.value_data else None,
        }


SerializedColumnFieldData = SerializedStringFieldData


class SerializedTableColumnData(ConfiguredBaseSerializer):
    title: str
    column_type: FieldType = Field(alias="columnType")
    column_data: SerializedColumnFieldData | None = Field(alias="columnMeta")

    def to_model(self) -> TableColumnData:
        return {
            "title": self.title,
            "column_type": self.column_type,
            "column_data": self.column_data.to_model() if self.column_data else None,
        }


class SerializedTableFieldData(ConfiguredBaseSerializer):
    columns: list[SerializedTableColumnData]

    def to_model(self) -> TableFieldData:
        return {
            "columns": [column.to_model() for column in self.columns],
        }


class SerializedListFieldData(ConfiguredBaseSerializer):
    base_type: FieldType = Field(alias="baseType")
    base_type_data: (
        SerializedTableFieldData
        | SerializedEnumFieldData
        | SerializedDictFieldData
        | SerializedDateFieldData
        | SerializedStringFieldData
    ) | None = Field(None, alias="baseTypeMeta")

    def to_model(self) -> ListFieldData:
        return {
            "base_type": self.base_type,
            "base_type_data": (
                self.base_type_data.to_model() if self.base_type_data else None
            ),
        }


SerializedFieldData = (
    SerializedTableFieldData
    | SerializedListFieldData
    | SerializedEnumFieldData
    | SerializedDictFieldData
    | SerializedDateFieldData
    | SerializedStringFieldData
)
