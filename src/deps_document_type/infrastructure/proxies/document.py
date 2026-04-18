import json
import logging

from deps_document_type.constants import V1_PREFIX
from deps_document_type.interfaces import IDocumentProxy

from .exceptions import DocumentProxyRequestError
from .generic import GenericProxy

__all__ = ["DocumentProxy"]


class DocumentProxy(IDocumentProxy, GenericProxy):
    v1_url_suffix = f"/api/document{V1_PREFIX}"
    exception = DocumentProxyRequestError

    def __init__(
        self, base_url: str, timeout: int = 60, ssl_verify: bool = False
    ) -> None:
        super().__init__(base_url)
        self._timeout = timeout
        self._ssl_verify = ssl_verify

        self._logger = logging.getLogger(self.__class__.__name__)

    def document_type_has_documents(self, document_type_id: str) -> bool:
        url = f"{self._base_url}{self.v1_url_suffix}/documents"
        data = {"types": json.dumps([document_type_id])}

        response = self._session.get(
            url, timeout=self._timeout, verify=self._ssl_verify, params=data
        )

        self._check_response(response)

        return bool(len(response.json()["result"]))
