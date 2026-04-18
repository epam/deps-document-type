from pydantic import Field

from deps_document_type.domain.model import DocumentTypeId
from deps_document_type.domain.model import Field as Field_  # noqa: WPS120
from deps_document_type.domain.model import FieldType

from .configured_base_serializer import ConfiguredBaseSerializer
from .field_data import SerializedFieldData

__all__ = [
    "SerializedField",
    "SerializedFieldAttachment",
    "SerializedFieldBase",
]


class SerializedFieldBase(ConfiguredBaseSerializer):
    name: str
    required: bool = False
    read_only: bool = Field(default=False, alias="readOnly")
    confidential: bool = False
    order: int | None = 0
    field_type: FieldType = Field(alias="fieldType")
    field_data: SerializedFieldData | None = Field(None, alias="fieldMeta")


class SerializedFieldAttachment(SerializedFieldBase):
    id: str | None = Field(None, alias="pk")
    code: str


class SerializedField(SerializedFieldBase):
    id: str | None = Field(None, alias="pk")
    code: str
    document_type_id: str | None = Field(None, alias="documentTypeCode")

    def to_model(self):
        return Field_(
            name=self.name,
            code=self.code,
            required=self.required,
            order=self.order,
            document_type_id=DocumentTypeId(self.document_type_id),
            field_type=self.field_type,
            field_data=self.field_data.to_model(),
            confidential=self.confidential,
            read_only=self.read_only,
        )

    @classmethod
    def from_model(cls, field: Field_) -> "SerializedField":
        return cls(
            id=field.code,
            code=field.code,
            document_type_id=field.document_type_id.id,
            order=field.order,
            required=field.required,
            name=field.name,
            field_type=field.field_type,
            field_data=field.field_data,
            confidential=field.confidential,
            read_only=field.read_only,
        )
