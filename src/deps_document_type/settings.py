from typing import Any

from deps_asb import ASBSettings
from deps_kafka import KafkaSettings
from deps_message_flow import MessagingDriverEnum
from deps_rabbitmq import RabbitMQTLSSettings
from pydantic import Field, ValidationInfo, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from deps_document_type.extras.datasource.settings import DatabaseSettings
from deps_document_type.extras.settings import (
    AuthenticationSettings,
    ServiceInfoSettings,
)


class CacheSettings(BaseSettings):
    ttl: int = Field(72000, validation_alias="CACHE_TTL")  # noqa: WPS432
    maxsize: int = Field(100, validation_alias="CACHE_MAXSIZE")
    enabled: bool = Field(default=False, validation_alias="CACHE_ENABLED")


class DocumentProxySettings(BaseSettings):
    url: str
    proxy_timeout: int = 60

    class Config:
        env_prefix = "DOCUMENT_"


class ExtractionProxySettings(BaseSettings):
    url: str
    proxy_timeout: int = 60

    class Config:
        env_prefix = "EXTRACTION_"


class Settings(BaseSettings):
    env: str = "development"
    version: str = "1.0"

    logger_level: str = Field("INFO", validation_alias="LOG_LEVEL")

    authentication: AuthenticationSettings = AuthenticationSettings()
    info: ServiceInfoSettings = ServiceInfoSettings()
    postgres: DatabaseSettings = DatabaseSettings()
    cache: CacheSettings = CacheSettings()

    messaging_driver: MessagingDriverEnum = Field(
        MessagingDriverEnum.RABBITMQ, validation_alias="MESSAGING_DRIVER"
    )
    messaging_driver_settings: Any = Field(
        None, validation_alias="MESSAGING_DRIVER_SETTINGS"
    )
    message_broker_connection_string: str

    documentation_enabled: bool = True

    instrumentation_enabled: bool = False

    document: DocumentProxySettings = DocumentProxySettings()
    extraction: ExtractionProxySettings = ExtractionProxySettings()

    model_config = SettingsConfigDict(use_enum_values=True)

    @field_validator("messaging_driver_settings")
    @classmethod
    def validate_messaging_driver_settings(
        cls, messaging_driver_settings: Any, info: ValidationInfo
    ) -> Any:  # noqa: N805, WPS110
        messaging_driver = info.data.get("messaging_driver")
        if not messaging_driver:
            raise ValueError("Invalid messaging driver")

        driver = MessagingDriverEnum(messaging_driver)
        if driver == MessagingDriverEnum.ASB:
            return ASBSettings()
        elif driver == MessagingDriverEnum.KAFKA:
            return KafkaSettings()
        elif driver == MessagingDriverEnum.RABBITMQ:
            return RabbitMQTLSSettings().dict()  # TODO: use BaseSettings

        raise ValueError(f"Driver {driver} is not implemented")

    @field_validator("cache")
    @classmethod
    def validate_cache_settings(
        cls, cache: CacheSettings, info: ValidationInfo
    ) -> CacheSettings:  # noqa: N805, WPS110
        if cache.enabled and not info.data.get("authentication").enabled:
            raise ValueError("Cache mustn't be enabled with disabled authorization.")
        return cache
