from collections import namedtuple

import pytest

from tests.fakes import FakeDocumentTypeRepository


@pytest.fixture(autouse=True)
def fake_document_type_repository(repositories):
    with repositories.document_type.override(FakeDocumentTypeRepository()):
        yield repositories.document_type()

    repositories.document_type.reset_override()


@pytest.fixture
def postgres_datasource_mock(mocker, containers):
    mock = mocker.Mock(containers.datasources.postgres_datasource())
    containers.datasources.postgres_datasource.override(mock)

    yield mock

    containers.datasources.reset_override()


@pytest.fixture
def application_mock(containers, mocker):
    with containers.application.override(mocker.Mock(containers.application.cls)):
        yield containers.application()


@pytest.fixture()
def document_proxy_mock(external_services, mocker):
    with external_services.document.override(
        mocker.Mock(external_services.document.cls)
    ) as proxy:
        yield proxy()


@pytest.fixture()
def extraction_proxy_mock(external_services, mocker):
    with external_services.extraction.override(
        mocker.Mock(external_services.extraction.cls)
    ) as proxy:
        yield proxy()


@pytest.fixture()
def extraction_proxy(external_services):
    yield external_services.extraction()


@pytest.fixture()
def test_document_type_row(test_document_type):
    """
    The SQLAlchemy `Row` object seeks to act as much like a Python named tuple as possible.
    """
    TestDocTypeRow = namedtuple(
        "TestDocTypeRow",
        [
            "id",
            "name",
            "tenant",
            "unifier_plugin",
            "extraction_plugin",
            "parsing_plugin",
            "template",
            "prototype",
            "azure_cloud_extractor",
            "non_extractor",
            "description",
            "created_at",
            "llm_type",
        ],
    )
    test_document_type_row = TestDocTypeRow(
        id=str(test_document_type.id),
        name=str(test_document_type.name),
        tenant=test_document_type.tenant.id,
        unifier_plugin=None,
        extraction_plugin=None,
        parsing_plugin=None,
        template=None,
        prototype=None,
        azure_cloud_extractor=None,
        non_extractor=None,
        description=test_document_type.description,
        created_at=test_document_type.created_at,
        llm_type=test_document_type.llm_type,
    )
    yield test_document_type_row
