from ..configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["AttachParsingPluginRequest", "AttachParsingPluginResponse"]


class AttachParsingPluginRequest(ConfiguredBaseSerializer):
    document_type: str


class AttachParsingPluginResponse(ConfiguredBaseSerializer):
    command_channel: str
