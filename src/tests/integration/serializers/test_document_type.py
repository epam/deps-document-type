from deps_document_type.domain.model import DocumentTypeBuilder, ExtractionType
from deps_document_type.shared.serializers import SerializedDocumentType


def test_serialized_document_type_with_plugin(
    document_type_repository, test_document_type, test_tenant, test_extraction_plugin
):
    test_document_type.attach_extractor(test_extraction_plugin)

    serialized_document_type = SerializedDocumentType.from_model(test_document_type)

    assert test_document_type.id.id == serialized_document_type.id
    assert test_document_type.tenant.id == serialized_document_type.tenant_id
    assert test_document_type.name.name == serialized_document_type.document_type
    assert test_document_type.extractor.engine == serialized_document_type.engine
    assert test_document_type.extractor.language == serialized_document_type.language
    assert ExtractionType.PLUGIN == serialized_document_type.extraction_type


def test_serialized_document_type_with_template(
    document_type_repository, test_document_type, test_tenant, test_template
):
    test_document_type.attach_extractor(test_template)

    serialized_document_type = SerializedDocumentType.from_model(test_document_type)

    assert test_document_type.id.id == serialized_document_type.id
    assert test_document_type.tenant.id == serialized_document_type.tenant_id
    assert test_document_type.name.name == serialized_document_type.document_type
    assert test_document_type.extractor.engine == serialized_document_type.engine
    assert test_document_type.extractor.language == serialized_document_type.language
    assert test_document_type.created_at == serialized_document_type.created_at
    assert test_document_type.description == serialized_document_type.description
    assert ExtractionType.TEMPLATE == serialized_document_type.extraction_type
