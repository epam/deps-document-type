from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, Path, Query, status
from pydantic.json_schema import SkipJsonSchema

from deps_document_type.api.auth import get_current_user_tenant
from deps_document_type.api.endpoint_marker import MarkerRoute
from deps_document_type.api.endpoint_visibility import Visibility
from deps_document_type.application import Application
from deps_document_type.containers import Containers
from deps_document_type.domain.model import ExtractionType
from deps_document_type.shared.serializers import (
    CreateDocumentTypeResponse,
    CreateEmptyDocumentTypeRequest,
    ResultedSerializedDocumentType,
    SerializedDocumentType,
)

types_router = APIRouter(
    prefix="/types", tags=["Document Types"], route_class=MarkerRoute
)


@types_router.get(
    "",
    status_code=status.HTTP_200_OK,
    response_model=ResultedSerializedDocumentType,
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
    return ResultedSerializedDocumentType.from_model(doc_types)


@types_router.get(
    "/{documentTypeName}",
    status_code=status.HTTP_200_OK,
    response_model=SerializedDocumentType,
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def get_or_create_document_type(
    document_type_name: str = Path(..., alias="documentTypeName"),
    application: Application = Depends(Provide[Containers.application]),
    current_tenant: str = Depends(get_current_user_tenant),
):
    document_type = application.get_or_create_document_type(
        document_type_name=document_type_name,
        tenant_id=current_tenant,
    )
    return SerializedDocumentType.from_model(document_type)


@types_router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=CreateDocumentTypeResponse,
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def create_empty_document_type(
    document_type_data: CreateEmptyDocumentTypeRequest,
    application: Application = Depends(Provide[Containers.application]),
    current_tenant: str = Depends(get_current_user_tenant),
):
    document_type = application.create_empty_document_type(
        name=document_type_data.name,
        tenant_id=current_tenant,
        description=document_type_data.description,
    )

    return CreateDocumentTypeResponse.from_model(document_type)
