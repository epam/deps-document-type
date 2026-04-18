import pytest

from deps_document_type.application import Application
from deps_document_type.domain.exceptions import NotFoundError
from deps_document_type.domain.model import DocumentTypeUpdated, IDocumentTypeRepository


@pytest.mark.prototype
def test_update_document_type_with_prototype__no_type__error(
    application: Application, test_document_type
):
    with pytest.raises(NotFoundError):
        application.update_document_type_with_prototype(
            prototype_id=test_document_type.id.id,
            tenant_id=test_document_type.tenant.id,
        )


@pytest.mark.prototype
def test_update_document_type_with_prototype__description_updated(
    fake_document_type_repository: IDocumentTypeRepository,
    application: Application,
    document_type_with_prototype,
    faker,
):
    fake_document_type_repository.save(document_type_with_prototype)
    document_type_id = document_type_with_prototype.id.id
    tenant_id = document_type_with_prototype.tenant.id
    new_description = faker.sentence()

    application.update_document_type_with_prototype(
        prototype_id=document_type_id,
        tenant_id=tenant_id,
        description=new_description,
    )

    actual_dtype = fake_document_type_repository.find_by_id_for_tenant(
        document_type_id=document_type_id,
        tenant=tenant_id,
    )
    assert actual_dtype.description == new_description
    assert (
        actual_dtype.extractor.engine == document_type_with_prototype.extractor.engine
    )
    assert (
        actual_dtype.extractor.language
        == document_type_with_prototype.extractor.language
    )


@pytest.mark.prototype
def test_update_document_type_with_prototype__prototype_updated(
    fake_document_type_repository: IDocumentTypeRepository,
    domain_event_publisher,
    application: Application,
    document_type_with_prototype,
    faker,
):
    fake_document_type_repository.save(document_type_with_prototype)
    document_type_id = document_type_with_prototype.id.id
    tenant_id = document_type_with_prototype.tenant.id
    new_engine = faker.word()
    new_language = faker.word()

    application.update_document_type_with_prototype(
        prototype_id=document_type_id,
        tenant_id=tenant_id,
        language=new_language,
        engine=new_engine,
    )

    actual_dtype = fake_document_type_repository.find_by_id_for_tenant(
        document_type_id=document_type_id,
        tenant=tenant_id,
    )
    assert actual_dtype.description == document_type_with_prototype.description
    assert actual_dtype.extractor.engine == new_engine
    assert actual_dtype.extractor.language == new_language
    assert (
        DocumentTypeUpdated(
            document_type=document_type_with_prototype.id(),
            tenant=document_type_with_prototype.tenant.id,
            llm_type=document_type_with_prototype.llm_type,
            engine=new_engine,
        )
        in domain_event_publisher.published_events
    )
