from fastapi import APIRouter, status

from deps_document_type.api.endpoint_marker import MarkerRoute
from deps_document_type.api.endpoint_visibility import Visibility

debug_router = APIRouter(route_class=MarkerRoute)


@debug_router.get(
    "/debug/500",
    tags=["Debug"],
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    openapi_extra={"visibility": Visibility.INTERNAL},
)
def raise_internal_server_error():
    raise ValueError()
