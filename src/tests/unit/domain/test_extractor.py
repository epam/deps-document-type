from deps_document_type.domain.model import Extractor
from tests.factories import FieldFactory

FIRST_ELEMENT: int = 0


def test_adding_field(test_document_type, test_extraction_plugin):
    new_field = FieldFactory(document_type_id=test_document_type.id)
    test_extraction_plugin.add_field(
        document_type_id=test_document_type.id,
        code=new_field.code,
        name=new_field.name,
        type_=new_field.field_type,
        field_data=new_field.field_data,
        required=new_field.required,
        order=new_field.order,
        confidential=new_field.confidential,
        read_only=new_field.read_only,
    )

    assert new_field in test_extraction_plugin.fields


def test_updating_field(test_document_type, test_extraction_plugin):
    field_to_update = test_extraction_plugin.fields[FIRST_ELEMENT]
    test_extraction_plugin.update_field(
        code=field_to_update.code,
        name=field_to_update.name,
        type_=field_to_update.field_type,
        field_data=field_to_update.field_data,
        required=not field_to_update.required,
        order=field_to_update.order,
        confidential=field_to_update.confidential,
        read_only=field_to_update.read_only,
    )


def test_deleting_field(test_document_type, test_extraction_plugin):
    field_to_delete = test_extraction_plugin.fields[FIRST_ELEMENT]
    test_extraction_plugin.delete_field(field_to_delete.code)

    assert field_to_delete not in test_extraction_plugin.fields


def test_update_info__no_data__not_updated_new_instance(faker, test_prototype):
    new_prototype = test_prototype.create_updated()

    assert new_prototype == test_prototype
    assert new_prototype is not test_prototype


def test_update_info__updated(faker, test_prototype):
    new_language = faker.word()
    new_engine = faker.word()

    new_prototype = test_prototype.create_updated(
        language=new_language, engine=new_engine
    )

    assert new_prototype.engine == new_engine
    assert new_prototype.language == new_language
    assert new_prototype.fields == test_prototype.fields
    assert new_prototype is not test_prototype
