from deps_document_type.domain.model import DocumentType
from tests.factories import FieldFactory

FIRST_ELEMENT: int = 0


def test_update__no_new_data__not_updated(
    test_document_type_prototype_with_field: DocumentType,
):
    field = test_document_type_prototype_with_field.extractor.fields[FIRST_ELEMENT]
    new_field = field.create_updated()

    assert new_field == field
    assert new_field is not field


def test_update__new_data__updated(
    test_document_type_prototype_with_field: DocumentType,
):
    field = test_document_type_prototype_with_field.extractor.fields[FIRST_ELEMENT]
    field1 = FieldFactory(document_type_id=field.document_type_id, code=field.code)
    new_field = field.create_updated(
        name=field1.name,
        type_=field1.field_type,
        field_data=field1.field_data,
        required=field1.required,
        order=field1.order,
        confidential=field1.confidential,
        read_only=field1.read_only,
    )

    assert new_field == field1
    assert new_field is not field1
