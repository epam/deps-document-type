import logging

from deps_document_type.domain.model import ExtractionFieldData
from deps_document_type.interfaces import IExtractionProxy

from .exceptions import ExtractionProxyRequestError
from .generic import GenericProxy

__all__ = ["InternalExtractionProxy"]


class InternalExtractionProxy(IExtractionProxy, GenericProxy):
    url_suffix = "/api-internal/extraction"
    exception = ExtractionProxyRequestError

    def __init__(
        self,
        base_url: str,
        timeout: int = 60,
        ssl_verify: bool = False,
    ) -> None:
        super().__init__(base_url)
        self._timeout = timeout
        self._ssl_verify = ssl_verify

        self._logger = logging.getLogger(self.__class__.__name__)

    def get_all_extraction_fields(self) -> list[ExtractionFieldData]:
        url = f"{self._base_url}{self.url_suffix}/fields"

        response = self._session.get(
            url,
            timeout=self._timeout,
            verify=self._ssl_verify,
        )

        self._check_response(response)

        return response.json()
