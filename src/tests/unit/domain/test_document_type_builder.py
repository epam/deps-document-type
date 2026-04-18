from deps_document_type.domain.model import DocumentTypeBuilder, DocumentTypeCreated


def test_document_type_builder_default_events_set_up(
    test_tenant, test_document_type, test_name
):
    expected_events = [
        DocumentTypeCreated(
            document_type=str(test_document_type.id),
            tenant=test_tenant.id,
            name=test_name.name,
        )
    ]

    assert test_document_type.id is not None
    assert test_document_type.tenant == test_tenant
    assert test_document_type.events == expected_events
