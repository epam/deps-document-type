from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends

from deps_document_type.api.endpoint_marker import MarkerRoute
from deps_document_type.api.endpoint_visibility import Visibility
from deps_document_type.containers import Containers
from deps_document_type.shared.serializers import BuildInfoModel

service_info_router = APIRouter(prefix="/service-info", route_class=MarkerRoute)


@service_info_router.get(
    "/version",
    tags=["Service Info"],
    response_model=BuildInfoModel,
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def get_build_info(build_info=Depends(Provide[Containers.core.build_info])):
    return BuildInfoModel(**build_info)
