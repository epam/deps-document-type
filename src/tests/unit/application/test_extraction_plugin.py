import pytest

from deps_document_type.domain.exceptions import AttachmentConflict
from deps_document_type.domain.model import ExtractionType


def test_attach_extraction_plugin__plugin_doesnt_exists__successful(
    application,
    test_document_type,
    test_extraction_plugin,
):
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
    )
    assert (
        attached_extraction_plugin.command_channel
        == f"{test_document_type.name.name}-{test_document_type.tenant.id}"
    )


def test_attach_extraction_plugin__plugin_exists__plugin_updated(
    application,
    fake_document_type_repository,
    test_document_type,
    test_extraction_plugin,
    test_empty_extraction_plugin,
):
    new_plugin_description = "new description"
    new_language = "new language"
    new_engine = "new engine"
    test_document_type.extraction_plugin = test_empty_extraction_plugin
    fake_document_type_repository.save(test_document_type)

    updated_extraction_plugin = application.attach_extractor(
        document_type_id=test_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        extraction_type=ExtractionType.PLUGIN,
        language=new_language,
        engine=new_engine,
        description=new_plugin_description,
        image_transformations=test_extraction_plugin.image_transformations,
    )
    doc_type = fake_document_type_repository.find_by_id_for_tenant(
        test_document_type.id.id,
        test_document_type.tenant.id,
    )
    assert updated_extraction_plugin.extractor.engine == new_engine
    assert updated_extraction_plugin.extractor.language == new_language
    assert (
        updated_extraction_plugin.extractor.command_channel
        == test_extraction_plugin.command_channel
    )
    assert (
        updated_extraction_plugin.extractor.image_transformations
        == test_extraction_plugin.image_transformations
    )
    assert doc_type.description == new_plugin_description


def test_attach_extraction_plugin__conflict(
    application,
    test_document_type,
    test_extraction_plugin,
    test_document_type_template_with_field,
    fake_document_type_repository,
):
    fake_document_type_repository.save(test_document_type_template_with_field)
    with pytest.raises(AttachmentConflict):
        application.attach_extractor(
            document_type_id=test_document_type_template_with_field.id.id,
            tenant_id=test_document_type_template_with_field.tenant.id,
            extraction_type=ExtractionType.PLUGIN,
            language=test_extraction_plugin.language,
            engine=test_extraction_plugin.engine,
            description=test_document_type_template_with_field.description,
        )
