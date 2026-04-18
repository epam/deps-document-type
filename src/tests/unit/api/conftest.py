import pytest
from starlette.testclient import TestClient

from deps_document_type.api.auth import get_current_user_tenant
from deps_document_type.domain.model import FieldType
from deps_document_type.shared.serializers import SerializedField
from tests.factories import FieldFactory


@pytest.fixture
def client_test_tenant(app, test_tenant):
    with TestClient(app) as client:
        app.dependency_overrides[get_current_user_tenant] = lambda: test_tenant.id
        yield client
        app.dependency_overrides = {}


@pytest.fixture
def field_dict():
    return SerializedField.from_model(FieldFactory(field_type=FieldType.STRING)).dict()
