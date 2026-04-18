import datetime as dt

from pydantic import Field

from deps_document_type.domain.model import DocumentType, ExtractionType

from .configured_base_serializer import ConfiguredBaseSerializer
from .field import SerializedField

__all__ = [
    "SerializedDocumentType",
    "CreateEmptyDocumentTypeRequest",
    "CreateDocumentTypeResponse",
    "ResultedSerializedDocumentType",
    "UpdateDocumentTypeLLMRequest",
    "UpdateDocumentTypeLLMResponse",
]


class SerializedDocumentType(ConfiguredBaseSerializer):
    id: str
    created_at: dt.datetime = Field(alias="createdAt")
    tenant_id: str = Field(alias="tenantId")
    document_type: str = Field(alias="documentType")
    extraction_type: ExtractionType | None = Field(None, alias="extractionType")
    fields: list[SerializedField] | None = None
    engine: str | None = None
    language: str | None = None
    description: str | None = None
    llm_type: str | None = Field(None, alias="llmType")

    @classmethod
    def from_model(cls, document_type: DocumentType) -> "SerializedDocumentType":
        return cls(
            id=document_type.id.id,
            tenant_id=document_type.tenant.id,
            document_type=document_type.name.name,
            description=document_type.description,
            created_at=document_type.created_at,
            llm_type=document_type.llm_type,
            fields=[
                SerializedField.from_model(field) for field in document_type.fields
            ],
            language=document_type.extractor.language,
            engine=document_type.extractor.engine,
            extraction_type=document_type.extraction_type,
        )


class CreateEmptyDocumentTypeRequest(ConfiguredBaseSerializer):
    name: str
    description: str | None = Field(None, max_length=100)


class CreateDocumentTypeResponse(ConfiguredBaseSerializer):
    document_type_id: str = Field(alias="documentTypeId")

    @classmethod
    def from_model(cls, document_type: DocumentType) -> "CreateDocumentTypeResponse":
        return cls(document_type_id=document_type.id.id)


class ResultedSerializedDocumentType(ConfiguredBaseSerializer):
    result: list[SerializedDocumentType]  # noqa: WPS110

    @classmethod
    def from_model(
        cls, serialized_document_types: list[DocumentType]
    ) -> "ResultedSerializedDocumentType":
        return cls(
            result=[
                SerializedDocumentType.from_model(doc_type)
                for doc_type in serialized_document_types
            ]
        )


class UpdateDocumentTypeLLMRequest(ConfiguredBaseSerializer):
    llm_type: str = Field(alias="llmType", min_length=3, max_length=100)


class UpdateDocumentTypeLLMResponse(ConfiguredBaseSerializer):
    document_type_id: str = Field(alias="documentTypeId")
    llm_type: str = Field(alias="llmType")

    @classmethod
    def from_model(cls, document_type: DocumentType) -> "UpdateDocumentTypeLLMResponse":
        return cls(
            document_type_id=document_type.id.id, llm_type=document_type.llm_type
        )
