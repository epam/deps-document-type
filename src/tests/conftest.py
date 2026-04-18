import random

import pytest
from fastapi import FastAPI
from pytest_factoryboy import register
from starlette.testclient import TestClient

from deps_document_type.api import auth
from deps_document_type.api.middleware import cache
from deps_document_type.domain.model import (
    DocumentTypeBuilder,
    DocumentTypeName,
    ExtractionType,
    Extractor,
    ExtractorBuilder,
    ParsingPlugin,
    Tenant,
    UnifierPlugin,
)
from deps_document_type.entrypoint import create_fastapi
from deps_document_type.infrastructure.access_management.context_vars import user
from tests.factories import ExtractionPluginFactory, FieldFactory, ListFieldDataFactory

from .fakes import FakeEventPublisher


@pytest.fixture(scope="session")
def app() -> FastAPI:
    fastapi_app = create_fastapi()

    yield fastapi_app


@pytest.fixture
def client(app):
    with TestClient(app) as client:
        yield client


@pytest.fixture(scope="session")
def session_containers(app):
    return app.containers


@pytest.fixture
def containers(session_containers):
    with session_containers.reset_singletons() as containers:
        yield containers


@pytest.fixture
def external_services(containers):
    return containers.external_services


@pytest.fixture
def repositories(containers):
    return containers.repositories


@pytest.fixture()
def document_type_repository(repositories):
    return repositories.document_type()


@pytest.fixture
def application(containers):
    yield containers.application()


@pytest.fixture(autouse=True)
def domain_event_publisher(containers):
    with containers.domain_event_publisher.override(FakeEventPublisher()):
        yield containers.domain_event_publisher()

    containers.domain_event_publisher.reset_override()


@pytest.fixture
def test_name():
    return DocumentTypeName("test_name")


@pytest.fixture
def test_tenant():
    return Tenant("test_tenant_id")


@pytest.fixture
def test_document_type(test_name, test_tenant):
    return (
        DocumentTypeBuilder.with_name(test_name.name).for_tenant(test_tenant.id).build()
    )


@pytest.fixture
def test_document_type_template_with_field(
    test_document_type, application, test_template
):
    empty_document_type = application.create_empty_document_type(
        name=test_document_type.name.name,
        tenant_id=test_document_type.tenant.id,
        description=test_document_type.description,
    )
    document_type_with_template_extractor = application.attach_extractor(
        document_type_id=empty_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        extraction_type=ExtractionType.TEMPLATE,
        language=test_template.language,
        engine=test_template.engine,
        description=test_document_type.description,
    )
    field = FieldFactory(
        document_type_id=document_type_with_template_extractor.id,
        field_data=None,
        confidential=False,
    )
    document_type_with_template_extractor.extractor.add_field(
        document_type_id=field.document_type_id,
        code=field.code,
        name=field.name,
        type_=field.field_type,
        field_data=field.field_data,
        required=field.required,
        order=field.order,
        confidential=field.confidential,
        read_only=field.read_only,
    )

    return document_type_with_template_extractor


@pytest.fixture
def document_type_with_prototype(test_document_type, application, test_prototype):
    empty_document_type = application.create_empty_document_type(
        name=test_document_type.name.name,
        tenant_id=test_document_type.tenant.id,
        description=test_document_type.description,
    )
    return application.attach_extractor(
        document_type_id=empty_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        extraction_type=ExtractionType.PROTOTYPE,
        language=test_prototype.language,
        engine=test_prototype.engine,
        description=test_document_type.description,
    )


@pytest.fixture
def test_document_type_prototype_with_field(document_type_with_prototype):
    field = FieldFactory(
        document_type_id=document_type_with_prototype.id,
        field_data=None,
        confidential=False,
    )
    document_type_with_prototype.extractor.add_field(
        document_type_id=field.document_type_id,
        code=field.code,
        name=field.name,
        type_=field.field_type,
        field_data=field.field_data,
        required=field.required,
        order=field.order,
        confidential=field.confidential,
        read_only=field.read_only,
    )

    return document_type_with_prototype


@pytest.fixture
def test_document_type_cloud_extractor(test_document_type, application, test_language):
    empty_document_type = application.create_empty_document_type(
        name=test_document_type.name.name,
        tenant_id=test_document_type.tenant.id,
        description=test_document_type.description,
    )
    return application.attach_extractor(
        document_type_id=empty_document_type.id.id,
        tenant_id=test_document_type.tenant.id,
        extraction_type=ExtractionType.AZURE_CLOUD_EXTRACTOR,
        language=test_language,
        engine="AZURE_FORM_RECOGNIZER",
        description=test_document_type.description,
    )


@pytest.fixture
def test_document_types(test_tenant):
    return (
        DocumentTypeBuilder.with_name(name).for_tenant(test_tenant.id).build()
        for name in ["test_doc_type_1", "test_doc_type_2", "test_doc_type_3"]
    )


@pytest.fixture
def test_plugins(test_tenant, test_extraction_plugin):
    doc_types = [
        DocumentTypeBuilder.with_name(name).for_tenant(test_tenant.id).build()
        for name in ["test_plugin_1", "test_plugin_2", "test_plugin_3"]
    ]
    for doc_type in doc_types:
        doc_type.attach_extractor(test_extraction_plugin)
    return doc_types


@pytest.fixture
def test_unifier_plugin(test_name, test_tenant):
    return UnifierPlugin(f"{test_name.name}-{test_tenant.id}")


@pytest.fixture
def test_parsing_plugin(test_name, test_tenant):
    return ParsingPlugin(f"{test_name.name}-{test_tenant.id}")


@pytest.fixture
def this_user(test_tenant):
    return dict(
        subject="Tiger",
        groups=[test_tenant.id],
        token="token",
        roles=[],
        organisation=test_tenant.id,
    )


@pytest.fixture(autouse=True)
def set_this_user(this_user):
    user.set(this_user)


@pytest.fixture
def image_transformations():
    return ["grayscaling", "blurring"]


@pytest.fixture
def test_extraction_plugin(
    extraction_plugin_factory,
    field_entity_factory,
    test_document_type,
    image_transformations,
) -> Extractor:
    plugin = extraction_plugin_factory(
        command_channel=f"{test_document_type.name.name}-{test_document_type.tenant.id}",
        fields=[
            field_entity_factory(document_type_id=test_document_type.id)
            for i in range(random.choice([1, 2, 3]))
        ],
        image_transformations=image_transformations,
    )
    return plugin


@pytest.fixture
def test_extraction_plugin_at_least_3_fields(
    extraction_plugin_factory,
    field_entity_factory,
    test_document_type,
) -> Extractor:
    plugin = extraction_plugin_factory(
        fields=[
            field_entity_factory(document_type_id=test_document_type.id)
            for _ in range(random.choice([3, 4, 5]))
        ],
    )
    return plugin


@pytest.fixture
def test_empty_extraction_plugin(test_document_type, field_entity_factory):
    return (
        ExtractorBuilder.of_type(ExtractionType.PLUGIN)
        .with_engine(None)
        .with_language(None)
        .with_image_transformations(None)
        .add_command_channel(None)
        .with_fields(
            [
                field_entity_factory(document_type_id=test_document_type.id)
                for i in range(random.choice([1, 2, 3]))
            ]
        )
        .build()
    )


@pytest.fixture
def test_engine():
    return "TESSERACT"


@pytest.fixture
def test_language():
    return "eng"


@pytest.fixture
def test_template(test_engine, test_language):
    return (
        ExtractorBuilder.of_type(ExtractionType.TEMPLATE)
        .with_engine(test_engine)
        .with_language(test_language)
        .build()
    )


@pytest.fixture
def test_prototype(test_engine, test_language):
    return (
        ExtractorBuilder.of_type(ExtractionType.PROTOTYPE)
        .with_engine(test_engine)
        .with_language(test_language)
        .build()
    )


@pytest.fixture
def test_extraction_plugin__no_fields(test_engine, test_language):
    return (
        ExtractorBuilder.of_type(ExtractionType.PLUGIN)
        .with_engine(test_engine)
        .with_language(test_language)
        .with_fields([])
        .build()
    )


@pytest.fixture
def test_llm() -> str:
    return random.choice(["gpt-4", "anthropic.claude", "gemini-pro"])


@pytest.fixture(autouse=True)
def mocked_cache_middleware(monkeypatch, mocker):
    monkeypatch.setattr(
        cache.CacheMiddleware, "_get_response_handler", mocker.Mock(return_value=None)
    )


@pytest.fixture(autouse=True)
def mocked_auth_middleware(monkeypatch, mocker):
    monkeypatch.setattr(auth, "set_user_from_jwt", mocker.Mock(return_value=None))


register(ExtractionPluginFactory)
register(ListFieldDataFactory)

from .shared_fixtures import *
