from uuid import uuid4

from deps_document_type.domain.model import (
    DocumentTypeBuilder,
    DocumentTypeCreated,
    ExtractionFieldData,
    ExtractionType,
)


def test_attach_unifier_plugin_new(application, test_name, test_tenant):
    expected_command_channel = f"{test_name.name}-{test_tenant.id}"

    test_output = application.attach_unifier_plugin(test_name.name, test_tenant.id)

    assert expected_command_channel == test_output.command_channel


def test_attach_unifier_plugin_existed(
    application,
    document_type_repository,
    test_name,
    test_tenant,
    test_document_type,
    test_unifier_plugin,
):
    test_document_type.unifier_plugin = test_unifier_plugin
    document_type_repository.save(test_document_type)

    test_output = application.attach_unifier_plugin(test_name.name, test_tenant.id)

    assert test_unifier_plugin == test_output


def test_attach_parsing_plugin_new(application, test_name, test_tenant):
    expected_command_channel = f"{test_name.name}-{test_tenant.id}"

    test_output = application.attach_parsing_plugin(test_name.name, test_tenant.id)

    assert expected_command_channel == test_output.command_channel


def test_attach_parsing_plugin_existed(
    application,
    document_type_repository,
    test_name,
    test_tenant,
    test_document_type,
    test_parsing_plugin,
):
    test_document_type.parsing_plugin = test_parsing_plugin
    document_type_repository.save(test_document_type)

    test_output = application.attach_parsing_plugin(test_name.name, test_tenant.id)

    assert test_parsing_plugin == test_output


def test_find_document_types_by_tenant(
    application,
    document_type_repository,
    test_document_type,
):
    document_type_repository.save(test_document_type)

    test_result = application.find_document_types_by_tenant(
        tenant_id=test_document_type.tenant.id
    )

    assert len(test_result) == 1
    assert test_document_type == test_result[0]


def test_attach_extraction_plugin__plugin_doesnt_exist__successful(
    application,
    test_document_type,
    test_extraction_plugin,
    domain_event_publisher,
):
    assert application._domain_event_publisher is domain_event_publisher
    domain_event_publisher.reset()

    empty_document_type = application.create_empty_document_type(
        name=test_document_type.name.name,
        tenant_id=test_document_type.tenant.id,
        description=test_document_type.description,
    )
    attached_extraction_plugin = application.attach_extractor(
        document_type_id=empty_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        extraction_type=ExtractionType.PLUGIN,
        language=test_extraction_plugin.language,
        engine=test_extraction_plugin.engine,
        description=test_document_type.description,
        image_transformations=test_extraction_plugin.image_transformations,
    )
    assert isinstance(domain_event_publisher.published_events[0], DocumentTypeCreated)
    assert (
        attached_extraction_plugin.extractor.language == test_extraction_plugin.language
    )
    assert attached_extraction_plugin.extractor.engine == test_extraction_plugin.engine
    assert (
        attached_extraction_plugin.extractor.image_transformations
        == test_extraction_plugin.image_transformations
    )


def test_attach_extraction_plugin__plugin_exists__plugin_updated(
    application,
    test_document_type,
    document_type_repository,
    test_empty_extraction_plugin,
):
    test_document_type.attach_extractor(test_empty_extraction_plugin)
    document_type_repository.save(test_document_type)

    updated_extraction_plugin = application.attach_extractor(
        document_type_id=test_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        extraction_type=ExtractionType.PLUGIN,
        language=test_empty_extraction_plugin.language,
        engine=test_empty_extraction_plugin.engine,
        description=test_document_type.description,
    )
    assert (
        updated_extraction_plugin.extractor.engine
        == test_empty_extraction_plugin.engine
    )
    assert updated_extraction_plugin.extractor.image_transformations is None


def test_attach_extraction_plugin__same_plugin_attach__plugin_not_attached(
    application,
    test_document_type,
    document_type_repository,
    test_empty_extraction_plugin,
    domain_event_publisher,
):
    test_document_type.attach_extractor(test_empty_extraction_plugin)
    document_type_repository.save(test_document_type)
    domain_event_publisher.reset()

    application.attach_extractor(
        document_type_id=test_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        extraction_type=ExtractionType.PLUGIN,
        language=test_empty_extraction_plugin.language,
        engine=test_empty_extraction_plugin.engine,
        description=test_document_type.description,
        image_transformations=test_empty_extraction_plugin.image_transformations,
    )

    assert not domain_event_publisher.published_events


def test_associating_doc_type_with_llm__llm_updated(
    application,
    test_document_type,
    test_llm,
    document_type_repository,
):
    test_document_type.llm = test_llm
    document_type_repository.save(test_document_type)

    new_llm = "some-new-unknown-to-the-system-llm"

    _ = application.associate_document_type_with_llm(
        test_document_type.id.id, test_document_type.tenant.id, new_llm
    )

    doc_type = document_type_repository.find_by_id_for_tenant(
        test_document_type.id.id, test_document_type.tenant.id
    )

    assert doc_type.llm_type == new_llm


def test_update_extraction_fields(
    application,
    test_document_type_template_with_field,
    document_type_repository,
    test_tenant,
):
    test_document_type_1 = (
        DocumentTypeBuilder.with_name(uuid4().hex).for_tenant(test_tenant.id).build()
    )
    test_document_type_2 = test_document_type_template_with_field

    document_types = [test_document_type_1, test_document_type_2]

    document_type_repository.save_all(document_types)

    existing_field = test_document_type_2.fields[0]

    fields = [
        ExtractionFieldData(
            document_type_id=test_document_type_1.id(),
            code=uuid4().hex,
            name=uuid4().hex,
            type="string",
            required=True,
            order=0,
            confidential=True,
            read_only=True,
            description=None,
        ),
        ExtractionFieldData(
            document_type_id=test_document_type_2.id(),
            code=uuid4().hex,
            name=uuid4().hex,
            type="string",
            required=True,
            order=0,
            confidential=True,
            read_only=True,
            description=None,
        ),
        ExtractionFieldData(
            document_type_id=test_document_type_2.id(),
            code=existing_field.code,
            name=existing_field.name,
            type=existing_field.field_type.value,
            required=not existing_field.required,
            order=existing_field.order + 1,
            confidential=existing_field.confidential,
            read_only=not existing_field.read_only,
            description=existing_field.field_data,
        ),
    ]

    application._update_extraction_fields(fields)

    document_types_mapping = {dt.id(): dt for dt in document_type_repository.get_all()}

    for field_data in fields:
        document_type = document_types_mapping.get(field_data["document_type_id"])

        assert document_type

        field = document_type.find_field_by_code(field_data["code"])

        assert field
        assert field_data["name"] == field.name
        assert field_data["confidential"] == field.confidential
        assert field_data["description"] == field.field_data
        assert field_data["order"] == field.order
        assert field_data["read_only"] == field.read_only
        assert field_data["required"] == field.required
        assert field_data["type"] == field.field_type.value
