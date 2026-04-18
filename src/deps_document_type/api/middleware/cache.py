import json
import logging
import re
from http import HTTPStatus
from typing import Callable

from cachetools import TTLCache
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.responses import StreamingResponse

from deps_document_type.constants import API_PREFIX
from deps_document_type.domain.exceptions import AuthError


class CacheMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, settings: dict[str, int]):
        super().__init__(app)
        self._types_cache: TTLCache[str, Response] = TTLCache(
            maxsize=settings["maxsize"],
            ttl=settings["ttl"],
        )
        self._logger = logging.getLogger(self.__class__.__name__)

    @property
    def request_mapper(self):
        return {
            ("GET", f"^{API_PREFIX}/types$"): self._get_response,
            (
                "PUT",
                f"^{API_PREFIX}/plugins/attach-unifier$",
            ): self._clean_cache_for_tenant,
            ("DELETE", rf"^{API_PREFIX}/types/[\w\-]+$"): self._clean_cache_for_tenant,
        }

    async def dispatch(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        if response_handler := self._get_response_handler(request):
            self._logger.debug(
                "Custom response_handler for method %s  to %s is selected."
                % (request.method, request.url.path)
            )
            return await response_handler(request, call_next)
        return await call_next(request)

    async def _get_response(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        if cached_response := self._get_cached_response(request):
            self._logger.debug("Return cached response.")
            return cached_response

        return await self._add_new_response_to_cache(request, call_next)

    def _get_cached_response(self, request: Request) -> Response | None:
        cache_key = self._get_cache_key(request)
        return self._types_cache.get(cache_key)

    async def _add_new_response_to_cache(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        response, succesfull = await self._make_request(request, call_next)
        if succesfull:
            response = await self._make_cached_response(response)
            self._add_response_to_cache(response, self._get_cache_key(request))
            self._logger.debug("Warming up document_types caching... ")
            return response
        self._logger.warning(
            "Status code %s doesn't allow add response to cache" % response.status_code
        )
        return response

    async def _make_request(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> tuple[Response, bool]:
        response = await call_next(request)
        return (response, self._is_response_successful(response))

    def _get_response_handler(self, request: Request) -> Callable | None:
        path = request.url.path
        for (method, url), response_handler in self.request_mapper.items():
            if request.method == method and re.match(url, path):
                self._logger.info(
                    "Custom response_handler for method %s  to %s is selected."
                    % (method, path)
                )
                return response_handler

    def _add_response_to_cache(self, response: Response, cache_key: str) -> None:
        self._types_cache[cache_key] = response
        self._logger.debug("Response added to cache. Key: %s" % (cache_key))

    async def _make_cached_response(self, response: StreamingResponse) -> Response:
        body_content = b""
        async for chunk in response.body_iterator:  # noqa: WPS519
            body_content += chunk  # type: ignore

        return Response(
            content=body_content,
            status_code=response.status_code,
            headers=response.headers,
            media_type=response.media_type,
            background=response.background,
        )

    def _get_cache_key(self, request: Request) -> str:
        try:
            return json.loads(request.headers["deps-token"])["organisation"]
        except KeyError:
            self._logger.error(
                "Headers don't content token. Headers %s" % request.headers
            )
            raise AuthError("No auth header.")

    async def _clean_cache_for_tenant(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        response, successful = await self._make_request(request, call_next)
        if successful:
            cache_key = self._get_cache_key(request)
            self._types_cache.pop(cache_key, [])
            self._logger.debug("Cache for tenant <<%s>> is cleaned" % cache_key)
        return response

    @staticmethod
    def _is_response_successful(response: Response) -> bool:
        return HTTPStatus.OK <= response.status_code < HTTPStatus.MULTIPLE_CHOICES
