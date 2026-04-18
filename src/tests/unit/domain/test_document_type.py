from copy import deepcopy

import pytest

from deps_document_type.domain.exceptions import AttachmentConflict, IllegalArgument
from deps_document_type.domain.model import (
    DocumentType,
    DocumentTypeUpdated,
    ParsingPlugin,
    ParsingPluginAttached,
    UnifierPlugin,
    UnifierPluginAttached,
)
from tests.factories import FieldFactory

FIRST_ELEMENT: int = 0


def test_attach_unifier_plugin_new_plugin(test_name, test_tenant, test_document_type):
    expected_command_channel = f"{test_name.name}-{test_tenant.id}"

    assert 1 == len(test_document_type.events)

    test_output = test_document_type.attach_unifier_plugin()

    assert expected_command_channel == test_output.command_channel
    assert 2 == len(test_document_type.events)
    assert isinstance(test_document_type.events[1], UnifierPluginAttached)


def test_attach_unifier_plugin_already_attached(test_document_type):
    test_plugin = UnifierPlugin(f"test_channel")
    test_document_type.unifier_plugin = test_plugin

    assert 1 == len(test_document_type.events)

    test_output = test_document_type.attach_unifier_plugin()

    assert test_plugin == test_output
    assert 1 == len(test_document_type.events)


def test_attach_parsing_plugin_new(test_name, test_tenant, test_document_type):
    expected_command_channel = f"{test_name.name}-{test_tenant.id}"

    assert 1 == len(test_document_type.events)

    test_output = test_document_type.attach_parsing_plugin()

    assert expected_command_channel == test_output.command_channel
    assert 2 == len(test_document_type.events)
    assert isinstance(test_document_type.events[1], ParsingPluginAttached)


def test_attach_parsing_plugin_already_attached(test_document_type):
    test_plugin = ParsingPlugin(f"test_channel")
    test_document_type.parsing_plugin = test_plugin

    assert 1 == len(test_document_type.events)

    test_output = test_document_type.attach_parsing_plugin()

    assert test_plugin == test_output
    assert 1 == len(test_document_type.events)


@pytest.mark.prototype
def test_add_prototype_field__added(
    document_type_with_prototype: DocumentType,
):
    field = FieldFactory(document_type_id=document_type_with_prototype.id)
    field = document_type_with_prototype.add_field(  # type: ignore
        code=field.code,
        name=field.name,
        type_=field.field_type,
        field_data=field.field_data,
        required=field.required,
        order=field.order,
        confidential=field.confidential,
        read_only=field.read_only,
    )

    assert field == field


@pytest.mark.prototype
def test_update_prototype_field__updated(
    test_document_type_prototype_with_field: DocumentType,
):
    field = FieldFactory(
        document_type_id=test_document_type_prototype_with_field.id,
        code=test_document_type_prototype_with_field.extractor.fields[
            FIRST_ELEMENT
        ].code,
    )
    field = test_document_type_prototype_with_field.update_field(  # type: ignore
        code=field.code,
        name=field.name,
        type_=field.field_type,
        field_data=field.field_data,
        required=field.required,
        order=field.order,
        confidential=field.confidential,
        read_only=field.read_only,
    )

    assert field == field


@pytest.mark.document_type
def test_change_description__changed(test_document_type, faker):
    new_description = faker.sentence()

    test_document_type.update_info(description=new_description)

    assert test_document_type.description == new_description


@pytest.mark.extractor
def test_update_info__no_data__not_updated(document_type_with_prototype):
    expected_document_type = deepcopy(document_type_with_prototype)

    document_type_with_prototype.update_info()

    assert document_type_with_prototype.extractor == expected_document_type.extractor


@pytest.mark.extractor
def test_update_info__updated(document_type_with_prototype, faker):
    new_language = faker.word()
    new_engine = faker.sentence()

    document_type_with_prototype.update_info(language=new_language, engine=new_engine)

    assert document_type_with_prototype.extractor.language == new_language
    assert document_type_with_prototype.extractor.engine == new_engine


@pytest.mark.extractor
def test_fields__without_extractors__empty_list(test_document_type):
    assert test_document_type.fields == []


@pytest.mark.extraction_plugin
def test_fields__with_extraction_plugin__ok(test_plugins, test_extraction_plugin):
    document_type_with_plugin = test_plugins[FIRST_ELEMENT]

    assert document_type_with_plugin.fields == test_extraction_plugin.fields


@pytest.mark.prototype
def test_fields__with_prototype__ok(test_document_type_prototype_with_field):
    assert (
        test_document_type_prototype_with_field.fields
        == test_document_type_prototype_with_field.extractor.fields
    )


@pytest.mark.template
def test_fields__with_template__ok(test_document_type_template_with_field):
    assert (
        test_document_type_template_with_field.fields
        == test_document_type_template_with_field.extractor.fields
    )


@pytest.mark.document_type
def test_associate_with_llm__ok_event_added(
    test_document_type: DocumentType, test_llm: str
):
    document_type_updated = DocumentTypeUpdated(
        document_type=test_document_type.id.id,
        tenant=test_document_type.tenant.id,
        llm_type=test_llm,
    )

    test_document_type.associate_with_llm(test_llm)

    assert test_document_type.llm_type == test_llm
    assert document_type_updated in test_document_type.events


@pytest.mark.document_type
def test_associate_with_llm__too_short_llm__error(test_document_type, faker):
    llm = faker.pystr(min_chars=1, max_chars=2)

    with pytest.raises(IllegalArgument):
        test_document_type.associate_with_llm(llm)


@pytest.mark.document_type
def test_associate_with_llm__too_long_llm__error(test_document_type, faker):
    llm = faker.pystr(min_chars=101, max_chars=120)

    with pytest.raises(IllegalArgument):
        test_document_type.associate_with_llm(llm)


@pytest.mark.document_type
def test_associate_with_llm__empty_string__error(test_document_type):
    with pytest.raises(IllegalArgument):
        test_document_type.associate_with_llm("")


@pytest.mark.document_type
def test_associate_with_llm__none__error(test_document_type):
    with pytest.raises(IllegalArgument):
        test_document_type.associate_with_llm(None)


@pytest.mark.tempalte
def test_update_template_field__updated(
    test_document_type_template_with_field: DocumentType,
):
    field = FieldFactory(
        document_type_id=test_document_type_template_with_field.id,
        code=test_document_type_template_with_field.extractor.fields[
            FIRST_ELEMENT
        ].code,
    )
    updated_field = test_document_type_template_with_field.update_field(
        code=field.code,
        name=field.name,
        type_=field.field_type,
        field_data=field.field_data,
        required=field.required,
        order=field.order,
        confidential=field.confidential,
        read_only=field.read_only,
    )

    assert updated_field == field


@pytest.mark.document_type
def test_attaching_template__prototype_already_attached__error(
    document_type_with_prototype,
    test_template,
) -> None:
    with pytest.raises(AttachmentConflict):
        document_type_with_prototype.attach_extractor(test_template)


@pytest.mark.document_type
@pytest.mark.parametrize(
    "extractor_name",
    [
        "test_prototype",
        "test_template",
        "test_extraction_plugin__no_fields",
    ],
)
def test_attaching_non_extractor__ok(
    test_document_type,
    extractor_name,
    request,
) -> None:
    test_extractor = request.getfixturevalue(extractor_name)

    assert test_document_type.extraction_type is None

    test_document_type.attach_extractor(test_extractor)

    assert test_document_type.extraction_type == test_extractor.extraction_type
    assert test_document_type.extractor.fields == test_extractor.fields
    assert test_document_type.extractor.language == test_extractor.language
    assert test_document_type.extractor.engine == test_extractor.engine


@pytest.mark.document_type
@pytest.mark.parametrize(
    "extractor_name",
    [
        "test_prototype",
        "test_template",
        "test_extraction_plugin__no_fields",
    ],
)
def test_attaching_same_extractor__ok(
    test_document_type,
    extractor_name,
    request,
) -> None:
    test_extractor = request.getfixturevalue(extractor_name)

    assert test_document_type.extraction_type is None

    test_document_type.attach_extractor(test_extractor)
    test_document_type.attach_extractor(test_extractor)


@pytest.mark.document_type
def test_engine__with_prototype_extraction__ok(
    document_type_with_prototype, test_engine
) -> None:
    assert document_type_with_prototype.engine == test_engine


@pytest.mark.document_type
def test_engine__with_empty_extraction__none(test_document_type) -> None:
    assert test_document_type.engine is None
