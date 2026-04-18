import pytest

from deps_document_type.domain.exceptions import NotFoundError
from deps_document_type.domain.model import (
    DocumentTypeBuilder,
    DocumentTypeFiltering,
    ExtractionType,
)
from deps_document_type.domain.model.document_type.tenant import Tenant
from tests.factories import FieldFactory


def test_save(document_type_repository, test_name, test_tenant, test_document_type):
    document_type_repository.save(test_document_type)
    test_output = document_type_repository.find_by_name_for_tenant(
        test_name.name, test_tenant.id
    )

    assert test_output == test_document_type


def test_save_document_type_changed(
    document_type_repository,
    test_name,
    test_tenant,
    test_document_type,
    test_unifier_plugin,
):
    document_type_repository.save(test_document_type)
    test_document_type.unifier_plugin = test_unifier_plugin
    test_document_type.description = "updated description"
    test_output = document_type_repository.find_by_name_for_tenant(
        test_name.name, test_tenant.id
    )

    assert test_output == test_document_type


def test_save_changed_document_type__add_parsing_plugin__updated(
    document_type_repository,
    test_name,
    test_tenant,
    test_document_type,
):
    document_type_repository.save(test_document_type)

    test_document_type.attach_parsing_plugin()

    document_type_repository.save(test_document_type)

    test_output = document_type_repository.find_by_name_for_tenant(
        test_name.name, test_tenant.id
    )

    assert test_output.parsing_plugin == test_document_type.parsing_plugin


def test_save_document_type_with_non_extractor_and_field_changed(
    document_type_repository,
    test_name,
    test_tenant,
    test_document_type,
):
    document_type_repository.save(test_document_type)
    field = FieldFactory(
        document_type_id=test_document_type.id,
        field_data=None,
        confidential=False,
    )
    test_document_type.extractor.add_field(
        document_type_id=test_document_type.id,
        code=field.code,
        name=field.name,
        type_=field.field_type,
        field_data=field.field_data,
        required=field.required,
        order=field.order,
        confidential=field.confidential,
        read_only=field.read_only,
    )
    test_output = document_type_repository.find_by_name_for_tenant(
        test_name.name, test_tenant.id
    )

    assert test_output == test_document_type


def test_save_document_type_not_changed(
    document_type_repository, test_name, test_tenant, test_document_type
):
    document_type_repository.save(test_document_type)
    document_type_repository.save(test_document_type)
    test_output = document_type_repository.find_by_name_for_tenant(
        test_name.name, test_tenant.id
    )

    assert test_output == test_document_type


def test_find_document_types_by_tenant(
    document_type_repository, test_tenant, test_document_types
):
    doc_types = []
    for doc_type in test_document_types:
        document_type_repository.save(doc_type)
        doc_types.append(doc_type)
    test_output = document_type_repository.find_by_tenant(test_tenant.id)

    assert len(test_output) == len(doc_types)
    for real_doc_type, test_doc_type in list(
        zip(
            sorted(doc_types, key=lambda dt: dt.created_at, reverse=True),
            test_output,
        )
    ):
        assert real_doc_type == test_doc_type


def test_find_document_types_by_tenant__extraction_type_plugin(
    document_type_repository, test_tenant, test_plugins
):
    doc_types = []
    for doc_type in test_plugins:
        document_type_repository.save(doc_type)
        doc_types.append(doc_type)
    test_output = document_type_repository.find_by_tenant(
        test_tenant.id, ExtractionType.PLUGIN
    )

    assert len(test_output) == len(doc_types)
    for real_doc_type, test_doc_type in list(
        zip(
            sorted(doc_types, key=lambda dt: dt.created_at, reverse=True),
            test_output,
        ),
    ):
        assert real_doc_type == test_doc_type


def test_find_document_types_by_tenant__extraction_type_template(
    document_type_repository, test_tenant, test_document_type_template_with_field
):
    document_type_repository.save(test_document_type_template_with_field)
    test_output = document_type_repository.find_by_tenant(
        test_tenant.id, ExtractionType.TEMPLATE
    )

    assert len(test_output) == 1
    assert test_document_type_template_with_field == test_output[0]


def test_get_all_document_types(document_type_repository):
    first_tenant = Tenant("tenant_1")
    second_tenant = Tenant("tenant_2")

    doc_types = []

    for name in ["type_1", "type_2", "type_3"]:
        doc_type = (
            DocumentTypeBuilder.with_name(name).for_tenant(first_tenant.id).build()
        )
        doc_types.append(doc_type)
        document_type_repository.save(doc_type)

    for name in ["type_4", "type_5", "type_6"]:
        doc_type = (
            DocumentTypeBuilder.with_name(name).for_tenant(second_tenant.id).build()
        )
        doc_types.append(doc_type)
        document_type_repository.save(doc_type)

    output_doc_types = document_type_repository.get_all()

    assert len(output_doc_types) == len(doc_types)


def test_find_document_type_by_id__success(
    test_document_type, document_type_repository
):
    document_type_repository.save(test_document_type)

    document_type = document_type_repository.find_by_id_for_tenant(
        document_type_id=test_document_type.id.id,
        tenant=test_document_type.tenant.id,
    )

    assert test_document_type == document_type


def test_find_document_type_by_id__not_found(
    test_document_type, document_type_repository
):
    with pytest.raises(NotFoundError):
        document_type_repository.find_by_id_for_tenant(
            document_type_id=test_document_type.id.id,
            tenant=test_document_type.tenant.id,
        )


def test_delete_document_type__success(test_document_type, document_type_repository):
    document_type_repository.save(test_document_type)
    document_type_repository.delete(test_document_type)

    document_type = document_type_repository.find_by_name_for_tenant(
        test_document_type.name.name, test_document_type.tenant.id
    )

    assert document_type is None


def test_document_type_with_parsing_plugin__ok(
    test_document_type, document_type_repository
):
    test_document_type.attach_parsing_plugin()
    document_type_repository.save(test_document_type)
    saved_doc_type = document_type_repository.find_by_id_for_tenant(
        document_type_id=test_document_type.id.id,
        tenant=test_document_type.tenant.id,
    )

    assert saved_doc_type.parsing_plugin is not None


def test_find_document_types_by_tenant__extraction_type_prototype(
    document_type_repository, test_tenant, test_document_type_prototype_with_field
):
    document_type_repository.save(test_document_type_prototype_with_field)
    test_output = document_type_repository.find_by_tenant(
        test_tenant.id, ExtractionType.PROTOTYPE
    )

    assert len(test_output) == 1
    assert test_document_type_prototype_with_field == test_output[0]


def test_find_document_types_by_tenant__extraction_type_azure(
    document_type_repository,
    test_tenant,
    test_document_type_cloud_extractor,
):
    document_type_repository.save(test_document_type_cloud_extractor)
    test_output = document_type_repository.find_by_tenant(
        test_tenant.id,
        ExtractionType.AZURE_CLOUD_EXTRACTOR,
    )

    assert len(test_output) == 1
    assert test_document_type_cloud_extractor == test_output[0]


def test_find_document_types_by_ids(document_type_repository):
    first_tenant = Tenant("tenant_1")
    second_tenant = Tenant("tenant_2")

    doc_types = []

    for name in ["type_1", "type_2", "type_3"]:
        doc_type = (
            DocumentTypeBuilder.with_name(name).for_tenant(first_tenant.id).build()
        )
        doc_types.append(doc_type)
        document_type_repository.save(doc_type)

    for name in ["type_4", "type_5", "type_6"]:
        doc_type = (
            DocumentTypeBuilder.with_name(name).for_tenant(second_tenant.id).build()
        )
        doc_types.append(doc_type)
        document_type_repository.save(doc_type)

    ids = [dt.id() for dt in doc_types[1:]]

    output_doc_types = document_type_repository.get_all(DocumentTypeFiltering(ids))

    assert len(output_doc_types) == len(ids)


def test_save_all__document_types_created(document_type_repository):
    first_tenant = Tenant("tenant_1")

    doc_types = []

    for name in ["type_1", "type_2", "type_3"]:
        doc_type = (
            DocumentTypeBuilder.with_name(name).for_tenant(first_tenant.id).build()
        )
        doc_types.append(doc_type)

    document_type_repository.save_all(doc_types)

    output_doc_types = sorted(
        document_type_repository.get_all(), key=lambda dt: dt.name.name
    )

    assert doc_types == output_doc_types


def test_save_all__document_types_updated(document_type_repository):
    first_tenant = Tenant("tenant_1")

    doc_types = []

    for name in ["type_1", "type_2", "type_3"]:
        doc_type = (
            DocumentTypeBuilder.with_name(name).for_tenant(first_tenant.id).build()
        )
        doc_types.append(doc_type)

    document_type_repository.save_all(doc_types)

    for dt in doc_types:
        dt.update_info(
            language="l1",
            engine="e1",
        )

    document_type_repository.save_all(doc_types)

    output_doc_types = sorted(
        document_type_repository.get_all(), key=lambda dt: dt.name.name
    )

    assert doc_types == output_doc_types


@pytest.mark.usefixtures("save_document_types_for_sorting")
def test_find_by_tenant__returns_newest_first(document_type_repository, test_tenant):
    result = document_type_repository.find_by_tenant(test_tenant.id)

    assert len(result) == 3
    assert result[0].name.name == "newest"
    assert result[1].name.name == "middle"
    assert result[2].name.name == "oldest"
