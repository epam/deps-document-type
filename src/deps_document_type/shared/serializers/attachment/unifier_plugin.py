from ..configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedUnifierPluginAttachment", "SerializedUnifierPlugin"]


class SerializedUnifierPluginAttachment(ConfiguredBaseSerializer):
    document_type: str


class SerializedUnifierPlugin(ConfiguredBaseSerializer):
    command_channel: str
