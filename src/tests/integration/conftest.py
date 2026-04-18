import time

import pytest

from deps_document_type.domain.model import DocumentTypeBuilder


@pytest.fixture
def application(containers):
    yield containers.application()


@pytest.fixture(autouse=True)
def session(containers):
    database = containers.datasources.postgres_datasource()
    connection = database.get_connection()

    class TrapForThreadLocalConnections:
        """
        This class is used instead of threading.local in Database, for allowing connection transactions management
        """

        connection = None

    TrapForThreadLocalConnections.connection = connection
    transaction = connection.begin_nested()
    database._registry = TrapForThreadLocalConnections
    try:
        yield
    finally:
        transaction.rollback()
    database.close()


@pytest.fixture
def save_document_types_for_sorting(document_type_repository, test_tenant):
    doc_type_1 = (
        DocumentTypeBuilder.with_name("oldest").for_tenant(test_tenant.id).build()
    )
    document_type_repository.save(doc_type_1)

    time.sleep(0.01)

    doc_type_2 = (
        DocumentTypeBuilder.with_name("middle").for_tenant(test_tenant.id).build()
    )
    document_type_repository.save(doc_type_2)

    time.sleep(0.01)

    doc_type_3 = (
        DocumentTypeBuilder.with_name("newest").for_tenant(test_tenant.id).build()
    )
    document_type_repository.save(doc_type_3)
