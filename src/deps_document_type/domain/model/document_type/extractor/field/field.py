from .....guards import Guard, ImmutableCheck
from ...document_type_id import DocumentTypeId
from ...field_type import FieldType
from .data import FieldData

__all__ = ["Field"]


class Field:
    code = Guard[str](str, ImmutableCheck())
    document_type_id = Guard[DocumentTypeId](DocumentTypeId, ImmutableCheck())
    name = Guard[str](str, ImmutableCheck())
    required = Guard[bool](bool, ImmutableCheck())
    field_type = Guard[FieldType](FieldType, ImmutableCheck())
    order = Guard[int](int, ImmutableCheck())
    field_data = Guard[FieldData](dict, ImmutableCheck())
    confidential = Guard[bool](bool, ImmutableCheck())
    read_only = Guard[bool](bool, ImmutableCheck())

    def __init__(
        self,
        code: str,
        document_type_id: DocumentTypeId,
        name: str,
        field_type: FieldType,
        field_data: FieldData | None,
        required: bool = False,
        order: int | None = 0,
        confidential: bool = False,
        read_only: bool = False,
    ) -> None:
        self.code = code
        self.document_type_id = document_type_id
        self.name = name
        self.required = required
        self.order = order
        self.field_type = field_type
        self.confidential = confidential
        self.read_only = read_only

        if field_data:
            self.field_data = field_data

    def __eq__(self, other):
        return all(
            [
                self.code == other.code,
                self.document_type_id == other.document_type_id,
                self.name == other.name,
                self.field_type == other.field_type,
                self.required == other.required,
                self.field_data == other.field_data,
                self.order == other.order,
                self.confidential == other.confidential,
                self.read_only == other.read_only,
            ]
        )

    def create_updated(
        self,
        name: str | None = None,
        type_: FieldType | None = None,
        field_data: FieldData | None = None,
        required: bool | None = None,
        order: int | None = None,
        confidential: bool | None = None,
        read_only: bool | None = None,
    ) -> "Field":
        return Field(
            code=self.code,
            document_type_id=self.document_type_id,
            name=name if name is not None else self.name,
            field_type=type_ if type_ is not None else self.field_type,
            field_data=field_data if field_data else self.field_data,
            required=required if required is not None else self.required,
            order=order if order is not None else self.order,
            confidential=(
                confidential if confidential is not None else self.confidential
            ),
            read_only=read_only if read_only is not None else self.read_only,
        )
