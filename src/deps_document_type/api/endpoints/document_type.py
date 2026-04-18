from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Body, Depends, Path, Query, Response, status
from pydantic.json_schema import SkipJsonSchema

from deps_document_type.api.auth import get_current_user_tenant
from deps_document_type.api.endpoint_marker import MarkerRoute
from deps_document_type.api.endpoint_visibility import Visibility
from deps_document_type.application import Application
from deps_document_type.containers import Containers
from deps_document_type.domain.model import ExtractionType
from deps_document_type.shared.serializers import (
    SerializedDocumentType,
    UpdateDocumentTypeLLMRequest,
    UpdateDocumentTypeLLMResponse,
)

types_router = APIRouter(
    prefix="/types", tags=["Document Types"], route_class=MarkerRoute
)


@types_router.get(
    "",
    status_code=status.HTTP_200_OK,
    response_model=list[SerializedDocumentType],
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def get_types_by_tenant(
    extraction_type: ExtractionType | SkipJsonSchema[None] = Query(
        default=None, alias="extractionType"
    ),
    application: Application = Depends(Provide[Containers.application]),
    current_tenant: str = Depends(get_current_user_tenant),
):
    doc_types = application.find_document_types_by_tenant(
        tenant_id=current_tenant, extraction_type=extraction_type
    )
    return [SerializedDocumentType.from_model(doc_type) for doc_type in doc_types]


@types_router.get(
    "/{documentTypeCode}",
    status_code=status.HTTP_200_OK,
    response_model=SerializedDocumentType,
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def get_type(
    document_type_code: str = Path(..., alias="documentTypeCode"),
    application: Application = Depends(Provide[Containers.application]),
    current_tenant: str = Depends(get_current_user_tenant),
):
    return SerializedDocumentType.from_model(
        application.find_document_type_by_id_for_tenant(
            document_type_id=document_type_code, tenant=current_tenant
        )
    )


@types_router.delete(
    "/{documentTypeId}",
    status_code=status.HTTP_204_NO_CONTENT,
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def delete_document_type(
    document_type_id: str = Path(..., alias="documentTypeId"),
    current_tenant: str = Depends(get_current_user_tenant),
    application: Application = Depends(Provide[Containers.application]),
):
    application.delete_document_type(document_type_id, current_tenant)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@types_router.put(
    "/{documentTypeId}/llm",
    status_code=status.HTTP_200_OK,
    response_model=UpdateDocumentTypeLLMResponse,
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def update_document_type_llm(
    document_type_id: str = Path(..., alias="documentTypeId"),
    update_document_type_llm_request: UpdateDocumentTypeLLMRequest = Body(...),
    application: Application = Depends(Provide[Containers.application]),
    current_tenant: str = Depends(get_current_user_tenant),
):
    document_type = application.associate_document_type_with_llm(
        document_type_id=document_type_id,
        tenant_id=current_tenant,
        llm_type=update_document_type_llm_request.llm_type,
    )

    return UpdateDocumentTypeLLMResponse.from_model(document_type)
