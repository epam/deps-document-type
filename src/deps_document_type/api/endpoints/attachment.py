from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Body, Depends

from deps_document_type.api.auth import get_current_user_tenant
from deps_document_type.api.endpoint_marker import MarkerRoute
from deps_document_type.api.endpoint_visibility import Visibility
from deps_document_type.application import Application
from deps_document_type.containers import Containers
from deps_document_type.shared.serializers import (
    AttachParsingPluginRequest,
    AttachParsingPluginResponse,
    SerializedUnifierPlugin,
    SerializedUnifierPluginAttachment,
)

plugins_router = APIRouter(prefix="/plugins", route_class=MarkerRoute)


@plugins_router.put(
    "/attach-unifier",
    response_model=SerializedUnifierPlugin,
    tags=["Plugins"],
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def attach_unifier_plugin(
    plugin_attachment: SerializedUnifierPluginAttachment = Body(...),
    current_tenant: str = Depends(get_current_user_tenant),
    application: Application = Depends(Provide[Containers.application]),
):
    plugin = application.attach_unifier_plugin(
        plugin_attachment.document_type, current_tenant
    )
    return {"command_channel": plugin.command_channel}


@plugins_router.put(
    "/attach-parsing",
    response_model=AttachParsingPluginResponse,
    tags=["Plugins"],
    openapi_extra={"visibility": Visibility.INTERNAL},
)
@inject
def attach_parsing_plugin(
    plugin_attachment: AttachParsingPluginRequest = Body(...),
    current_tenant: str = Depends(get_current_user_tenant),
    application: Application = Depends(Provide[Containers.application]),
):
    parsing_plugin = application.attach_parsing_plugin(
        plugin_attachment.document_type, current_tenant
    )
    return AttachParsingPluginResponse(command_channel=parsing_plugin.command_channel)
