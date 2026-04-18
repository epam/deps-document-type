from typing import Any, Dict, Type

from dependency_injector import containers, providers, resources
from deps_asb import ASBClient, ASBConsumer, ASBProducer
from deps_kafka import KafkaClient, KafkaConsumer, KafkaProducer
from deps_message_flow import MessagingDriverEnum
from deps_message_flow.commands.producer import CommandProducer
from deps_message_flow.events.publisher import DomainEventPublisher
from deps_message_flow.messaging.consumer import IMessageConsumer
from deps_message_flow.messaging.producer import IMessageProducer
from deps_rabbitmq import RabbitMQClient, RabbitMQConsumer, RabbitMQProducer

from deps_document_type.application import Application
from deps_document_type.constants import PROJECT_NAME
from deps_document_type.domain.model.document_type.interfaces import (
    IDocumentTypeRepository,
)
from deps_document_type.extras.auth.deps_auth import DepsAuthService
from deps_document_type.extras.auth.deps_jwt import JWTAuthService
from deps_document_type.extras.datasource import Database
from deps_document_type.extras.datasource.constants import DBDialect, DBDriver
from deps_document_type.infrastructure.proxies import (
    DocumentProxy,
    InternalExtractionProxy,
)
from deps_document_type.infrastructure.repositories import DocumentTypeRepository
from deps_document_type.interfaces import IDocumentProxy, IExtractionProxy
from deps_document_type.messaging.dispatcher import make_message_dispatcher

MessagingClient = Type[ASBClient | KafkaClient | RabbitMQClient]


class DatabaseResource(resources.Resource):
    def init(
        self,
        username: str,
        password: str,
        host: str,
        port: int,
        database: str,
        dialect: DBDialect,
        driver: DBDriver,
        require_secure_transport: bool,
        sslkey: str,
        sslcert: str,
        sslrootcert: str,
        sslmode: str,
    ) -> Database:
        db = Database(
            username=username,
            password=password,
            host=host,
            port=port,
            database=database,
            dialect=dialect,
            driver=driver,
            require_secure_transport=require_secure_transport,
            sslkey=sslkey,
            sslcert=sslcert,
            sslrootcert=sslrootcert,
            sslmode=sslmode,
        )
        db.connect()
        return db

    def shutdown(self, resource: Database) -> None:
        resource.close()


class MessageBrokerResource(resources.Resource):
    def init(
        self,
        driver_type: str,
        expected_driver: str,
        client: MessagingClient,
        message_connection_string: str,
        **kwargs: Dict[str, Any],
    ) -> MessagingClient | None:
        return (
            client(message_connection_string, **kwargs)
            if driver_type == expected_driver
            else None
        )

    def shutdown(self, resource: MessagingClient | None) -> None:
        if resource:
            resource.close()


class MessageBrokers(containers.DeclarativeContainer):
    config = providers.Configuration()
    messaging_driver_settings = providers.Dependency(instance_of=object)

    broker_client: providers.Provider[MessagingClient] = providers.Selector(
        config.messaging_driver,
        asb=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.ASB.value,
            expected_driver=config.messaging_driver,
            client=ASBClient,
            message_connection_string=config.message_broker_connection_string,
            asb_settings=messaging_driver_settings,
        ),
        kafka=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.KAFKA.value,
            expected_driver=config.messaging_driver,
            client=KafkaClient,
            message_connection_string=config.message_broker_connection_string,
            settings=messaging_driver_settings,
        ),
        rabbitmq=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.RABBITMQ.value,
            expected_driver=config.messaging_driver,
            client=RabbitMQClient,
            message_connection_string=config.message_broker_connection_string,
            settings=messaging_driver_settings,
        ),
    )


class Messaging(containers.DeclarativeContainer):
    config = providers.Configuration()
    message_brokers = providers.DependenciesContainer()

    producer: providers.Provider[IMessageProducer] = providers.Selector(
        config.messaging_driver,
        asb=providers.Singleton(
            ASBProducer,
            client=message_brokers.broker_client,
            topic_name=config.messaging_driver_settings.topic_name,
        ),
        kafka=providers.Singleton(
            KafkaProducer,
            client=message_brokers.broker_client,
        ),
        rabbitmq=providers.Singleton(
            RabbitMQProducer,
            client=message_brokers.broker_client,
        ),
    )
    consumer: providers.Provider[IMessageConsumer] = providers.Selector(
        config.messaging_driver,
        asb=providers.Singleton(
            ASBConsumer,
            client=message_brokers.broker_client,
            topic_name=config.messaging_driver_settings.topic_name,
            custom_subscription_name=PROJECT_NAME,
        ),
        kafka=providers.Singleton(
            KafkaConsumer,
            client=message_brokers.broker_client,
        ),
        rabbitmq=providers.Singleton(
            RabbitMQConsumer,
            client=message_brokers.broker_client,
        ),
    )


class Core(containers.DeclarativeContainer):
    config = providers.Configuration()
    build_info: providers.Provider[Dict] = providers.Dict(
        {
            "build_tag": config.info.tag,
            "build_date": config.info.date,
            "commit_hash": config.info.hash,
        },
    )


class Datasources(containers.DeclarativeContainer):
    config = providers.Configuration()

    postgres_datasource: providers.Provider[Database] = providers.Resource(
        DatabaseResource,
        config.user,
        config.password,
        config.host,
        config.port,
        config.db,
        config.dialect,
        config.driver,
        config.require_secure_transport,
        sslkey=config.ssl.key,
        sslcert=config.ssl.cert,
        sslrootcert=config.ssl.rootcert,
        sslmode=config.ssl.mode,
    )


class Repositories(containers.DeclarativeContainer):
    datasources = providers.DependenciesContainer()

    document_type: providers.Singleton[IDocumentTypeRepository] = providers.Singleton(
        DocumentTypeRepository,
        database=datasources.postgres_datasource,
    )


class ExternalServices(containers.DeclarativeContainer):
    config = providers.Configuration()

    document: providers.Provider[IDocumentProxy] = providers.Singleton(
        DocumentProxy,
        base_url=config.document.url,
        timeout=config.document.proxy_timeout,
        ssl_verify=config.ssl_verify,
    )
    extraction: providers.Provider[IExtractionProxy] = providers.Singleton(
        InternalExtractionProxy,
        base_url=config.extraction.url,
        timeout=config.extraction.proxy_timeout,
        ssl_verify=config.ssl_verify,
    )


class Containers(containers.DeclarativeContainer):
    config = providers.Configuration()

    core: providers.Container[Core] = providers.Container(Core, config=config)

    external_services: providers.Container[ExternalServices] = providers.Container(
        ExternalServices,
        config=config,
    )

    messaging_driver_settings = providers.Dependency(instance_of=object)
    message_brokers: providers.Container[MessageBrokers] = providers.Container(
        MessageBrokers,
        config=config,
        messaging_driver_settings=messaging_driver_settings,
    )
    messaging: providers.Container[Messaging] = providers.Container(
        Messaging, config=config, message_brokers=message_brokers
    )

    datasources: providers.Container[Datasources] = providers.Container(
        Datasources, config=config.postgres
    )
    jwt_auth_service: providers.Singleton[JWTAuthService] = providers.Singleton(
        JWTAuthService,
        config.authentication.certs_endpoint,
        config.authentication.encryption_algorithm,
        config.authentication.verify_ssl,
    )
    deps_auth_service: providers.Singleton[DepsAuthService] = providers.Singleton(
        DepsAuthService,
        jwt_auth_service,
    )
    domain_event_publisher: providers.Singleton[DomainEventPublisher] = (
        providers.Singleton(
            DomainEventPublisher,
            messaging.producer,
        )
    )
    repositories: providers.Container[Repositories] = providers.Container(
        Repositories,
        datasources=datasources,
    )
    message_dispatcher: providers.Singleton[IMessageConsumer] = providers.Singleton(
        make_message_dispatcher,
        messaging.consumer,
        messaging.producer,
    )
    command_producer: providers.Singleton[CommandProducer] = providers.Singleton(
        CommandProducer,
        messaging.producer,
    )
    application: providers.Singleton[Application] = providers.Singleton(
        Application,
        document_type_repository=repositories.document_type,
        domain_event_publisher=domain_event_publisher,
        document_proxy=external_services.document,
        extraction_proxy=external_services.extraction,
    )
