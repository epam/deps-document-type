import json
from unittest.mock import AsyncMock

import pytest
from starlette.responses import StreamingResponse

from deps_document_type.api.middleware import cache
from deps_document_type.constants import API_PREFIX
from deps_document_type.domain.model import DocumentType
from deps_document_type.shared.serializers.attachment import (
    SerializedUnifierPluginAttachment,
)

alian_user = {"organisation": "gear"}


@pytest.fixture(autouse=True)
def mocked_cache_middleware(monkeypatch):
    monkeypatch.undo()


@pytest.fixture
def cache_middleware(app):
    middleware = app.middleware_stack.app
    yield middleware
    middleware._types_cache.clear()


class TestCacheMiddleware:
    url = API_PREFIX + "/types"

    def test_get_document_types__response_added_to_cache(
        self,
        fake_document_type_repository,
        cache_middleware,
        client,
        this_user,
        test_document_type,
    ):
        fake_document_type_repository.save(test_document_type)

        client.get(self.url, headers={"deps-token": json.dumps(this_user)})
        assert this_user["organisation"] in cache_middleware._types_cache

    def test_get_document_types__failed_request_doesnt_added_to_cache(
        self, monkeypatch, cache_middleware, client, this_user
    ):
        monkeypatch.setattr(
            cache.CacheMiddleware,
            "_make_request",
            AsyncMock(
                return_value=(
                    StreamingResponse(
                        status_code=400, content=(x for x in json.dumps({}))
                    ),
                    False,
                )
            ),
        )
        client.get(self.url, headers={"deps-token": json.dumps(this_user)})

        assert len(cache_middleware._types_cache) == 0

    def test_attach_unifier_plugin__cached_cleaned_for_tenant(
        self,
        test_document_type,
        cache_middleware,
        client,
        this_user,
        fake_document_type_repository,
        test_name,
    ):
        test_attachment = SerializedUnifierPluginAttachment(
            document_type=test_name.name
        )
        fake_document_type_repository.save(test_document_type)
        client.get(self.url, headers={"deps-token": json.dumps(this_user)})
        cache_middleware._types_cache[alian_user["organisation"]] = []

        assert len(cache_middleware._types_cache) == 2

        client.put(
            API_PREFIX + "/plugins/attach-unifier",
            headers={"deps-token": json.dumps(this_user)},
            json=test_attachment.dict(),
        )

        assert len(cache_middleware._types_cache) == 1
        assert alian_user["organisation"] in cache_middleware._types_cache
        assert this_user["organisation"] not in cache_middleware._types_cache

    def test_cache_is_empty__no_errors_for_cleaning(
        self,
        cache_middleware,
        client,
        this_user,
        test_name,
    ):
        test_attachment = SerializedUnifierPluginAttachment(
            document_type=test_name.name
        )
        client.put(
            API_PREFIX + "/plugins/attach-unifier",
            headers={"deps-token": json.dumps(this_user)},
            json=test_attachment.dict(),
        )

        assert len(cache_middleware._types_cache) == 0

    def test_unhandled_requests_doesnt_affect_to_cache(
        self,
        cache_middleware,
        test_document_type,
        fake_document_type_repository,
        client,
        this_user,
    ):
        fake_document_type_repository.save(test_document_type)
        headers = {"deps-token": json.dumps(this_user)}
        client.get(API_PREFIX + "/pugins/attach-unifier", headers=headers)
        client.get(f"{API_PREFIX}/types/{test_document_type.id}")

        assert len(cache_middleware._types_cache) == 0

    def test_delete_template__clean_tenant_cache(
        self,
        cache_middleware,
        test_document_type: DocumentType,
        client,
        test_template,
        this_user,
        fake_document_type_repository,
        document_proxy_mock,
    ):
        fake_document_type_repository.save(test_document_type)
        document_proxy_mock.document_type_has_documents.return_value = False
        cache_middleware._types_cache = {
            this_user["organisation"]: "data_this",
            alian_user["organisation"]: "alien_data",
        }

        client.delete(
            f"{API_PREFIX}/types/{test_document_type.id}",
            headers={"deps-token": json.dumps(this_user)},
        )
        assert len(cache_middleware._types_cache) == 1
        assert alian_user["organisation"] in cache_middleware._types_cache
        assert this_user["organisation"] not in cache_middleware._types_cache
