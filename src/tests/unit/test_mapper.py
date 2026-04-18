from deps_document_type.domain.model import DocumentTypeBuilder, ExtractionType
from deps_document_type.infrastructure.repositories.document_type.mapper import (
    DocumentTypeMapper,
    ExtractorMapper,
    FieldMapper,
    PluginMapper,
)


def test_plugin_mapper_to_json(test_name, test_tenant, test_unifier_plugin):
    expected_output = {"command_channel": f"{test_name.name}-{test_tenant.id}"}

    test_output = PluginMapper.unifier_to_json(test_unifier_plugin)

    assert expected_output == test_output


def test_plugin_mapper_from_json(test_name, test_tenant, test_unifier_plugin):
    test_input = {"command_channel": f"{test_name.name}-{test_tenant.id}"}

    test_output = PluginMapper.unifier_from_json(test_input)

    assert test_unifier_plugin == test_output


def test_field_from_dict(test_extraction_plugin):
    list_fields_dict = []
    for field in test_extraction_plugin.fields:
        list_fields_dict.append(
            {
                "code": field.code,
                "document_type_id": field.document_type_id.id,
                "required": field.required,
                "order": field.order,
                "name": field.name,
                "field_type": field.field_type,
                "field_data": field.field_data,
                "confidential": field.confidential,
                "read_only": field.read_only,
            }
        )

    extraction_plugin_fields = [
        FieldMapper.field_from_dict(field) for field in list_fields_dict
    ]

    assert extraction_plugin_fields == test_extraction_plugin.fields


def test_field_to_dict(test_extraction_plugin):
    for field in test_extraction_plugin.fields:
        expected_dict = {
            "code": field.code,
            "document_type_id": field.document_type_id.id,
            "name": field.name,
            "required": field.required,
            "order": field.order,
            "field_type": field.field_type,
            "field_data": field.field_data,
            "confidential": field.confidential,
            "read_only": field.read_only,
        }

        field_dict = FieldMapper.field_to_dict(field)

        assert field_dict == expected_dict


def test_extractor_to_json(test_extraction_plugin):
    expected_json = {
        "command_channel": test_extraction_plugin.command_channel,
        "engine": test_extraction_plugin.engine,
        "language": test_extraction_plugin.language,
        "image_transformations": test_extraction_plugin.image_transformations,
        "fields": [],
    }

    del test_extraction_plugin.fields
    extraction_plugin_json = ExtractorMapper.extractor_to_json(test_extraction_plugin)

    assert extraction_plugin_json == expected_json


def test_extractor_from_dict(test_extraction_plugin):
    del test_extraction_plugin.fields
    excpected_dict = {
        "command_channel": test_extraction_plugin.command_channel,
        "engine": test_extraction_plugin.engine,
        "language": test_extraction_plugin.language,
        "image_transformations": test_extraction_plugin.image_transformations,
        "fields": test_extraction_plugin.fields,
    }
    extraction_plugin = ExtractorMapper.extractor_from_dict(
        of_type=ExtractionType.PLUGIN,
        raw_extractor=excpected_dict,
    )

    assert test_extraction_plugin == extraction_plugin


def test_document_type_mapper_to_dict(test_document_type):
    expected_output = {
        "id": str(test_document_type.id),
        "name": str(test_document_type.name),
        "tenant": test_document_type.tenant.id,
        "unifier_plugin": None,
        "extraction_plugin": None,
        "parsing_plugin": None,
        "template": None,
        "prototype": None,
        "description": test_document_type.description,
        "created_at": test_document_type.created_at,
        "llm_type": None,
        "non_extractor": ExtractorMapper.extractor_to_json(
            test_document_type.extractor
        ),
        "azure_cloud_extractor": None,
    }

    test_output = DocumentTypeMapper.to_dict(test_document_type)

    assert expected_output == test_output


def test_document_type_mapper_from_row(test_document_type, test_document_type_row):
    test_output = DocumentTypeMapper.from_row(test_document_type_row)

    assert test_document_type == test_output


def test_document_type_mapper_find_diff(test_document_type):
    test_input1 = {
        "id": str(test_document_type.id),
        "name": str(test_document_type.name),
        "tenant": test_document_type.tenant.id,
        "unifier_plugin": '{"command_channel": "test_channel"}',
    }

    test_input2 = {
        "id": str(test_document_type.id),
        "name": str(test_document_type.name),
        "tenant": test_document_type.tenant.id,
        "unifier_plugin": None,
    }

    expected_output = {"unifier_plugin": '{"command_channel": "test_channel"}'}

    test_output = DocumentTypeMapper.find_difference(test_input1, test_input2)

    assert expected_output == test_output
