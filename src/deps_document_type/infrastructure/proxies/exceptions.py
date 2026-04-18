from deps_document_type.domain.exceptions import RestClientError

__all__ = ["DocumentProxyRequestError", "ExtractionProxyRequestError"]


class DocumentProxyRequestError(RestClientError):
    pass


class ExtractionProxyRequestError(RestClientError):
    pass
