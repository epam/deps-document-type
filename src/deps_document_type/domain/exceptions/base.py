class BaseDocumentTypeException(Exception):
    code = "document_type_exception"


class IllegalArgument(BaseDocumentTypeException):
    code = "illigal_argument"


class NotFoundError(BaseDocumentTypeException):
    code = "not_found_error"


class AttachmentConflict(BaseDocumentTypeException):
    code = "attachment_conflict"


class DocumentTypeAlreadyExists(BaseDocumentTypeException):
    code = "document_type_already_exists"


class DocumentTypeHasDocuments(BaseDocumentTypeException):
    code = "document_type_has_documents"


class FieldAlreadyExistsError(BaseDocumentTypeException):
    def __init__(self, code: str):
        self.code = f"Field with code '{code}' already exists in the extractor."


class FieldNotFoundError(BaseDocumentTypeException):
    def __init__(self, code: str):
        self.code = f"Field with code '{code}' not found in the extractor."


class InvariantError(BaseDocumentTypeException):
    code = "invariant_error"


class RestClientError(BaseDocumentTypeException):
    code = "rest_client_error"
