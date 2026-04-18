import logging
from typing import Any

from deps_message_flow.events.publisher import DomainEventPublisher

from deps_document_type.constants import DOCUMENT_TYPE_DESTINATION
from deps_document_type.domain.exceptions import (
    DocumentTypeAlreadyExists,
    DocumentTypeHasDocuments,
)
from deps_document_type.domain.model import (
    DocumentType,
    DocumentTypeBuilder,
    DocumentTypeFiltering,
    ExtractionFieldData,
    ExtractionType,
    ExtractorBuilder,
    Field,
    FieldData,
    FieldType,
    ParsingPlugin,
    UnifierPlugin,
)
from deps_document_type.domain.model.document_type.interfaces import (
    IDocumentTypeRepository,
)
from deps_document_type.interfaces import IDocumentProxy, IExtractionProxy
from deps_document_type.shared.serializers import SerializedField


class Application:  # noqa: WPS214
    def __init__(
        self,
        document_type_repository: IDocumentTypeRepository,
        domain_event_publisher: DomainEventPublisher,
        document_proxy: IDocumentProxy,
        extraction_proxy: IExtractionProxy,
    ) -> None:
        self._document_type_repository = document_type_repository
        self._domain_event_publisher = domain_event_publisher
        self._document_proxy = document_proxy
        self._extraction_proxy = extraction_proxy

        self._logger = logging.getLogger(self.__class__.__name__)

    def initialize(self) -> None:
        try:
            fields = self._extraction_proxy.get_all_extraction_fields()

            self._update_extraction_fields(fields=fields)

        except Exception as err:
            self._logger.error(
                "Failed to sync extraction fields: %s",
                str(err),
                exc_info=True,
            )
        else:
            self._logger.info("Successfully synced extraction fields.")

    def attach_unifier_plugin(
        self, a_document_type_name: str, a_tenant_id: str
    ) -> UnifierPlugin:
        document_type = self._find_or_create_document_type(
            a_document_type_name, a_tenant_id
        )

        unifier_plugin = document_type.attach_unifier_plugin()

        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return unifier_plugin

    def attach_parsing_plugin(
        self, a_document_type_name: str, a_tenant_id: str
    ) -> ParsingPlugin:
        document_type = self._find_or_create_document_type(
            a_document_type_name, a_tenant_id
        )
        parsing_plugin = document_type.attach_parsing_plugin()
        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return parsing_plugin

    def get_all_document_types(self) -> list[DocumentType]:
        return self._document_type_repository.get_all()

    def get_document_types_for_unifier(self) -> list[dict[str, Any]]:
        return [
            {
                "document_type": document_type.id.id,
                "tenant": document_type.tenant.id,
                "command_channel": (
                    document_type.unifier_plugin.command_channel
                    if document_type.unifier_plugin
                    else None
                ),
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_extraction(self) -> list[dict[str, Any]]:
        return [
            {
                "document_type_id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
                "name": document_type.name.name,
                "extraction_type": document_type.extraction_type,
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_document_service(self) -> list[dict[str, Any]]:
        return [
            {
                "document_type": document_type.id.id,
                "tenant": document_type.tenant.id,
                "name": document_type.name.name,
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_workflow_service(self) -> list[dict[str, Any]]:
        return [
            {
                "document_type_id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
                "image_transformations": (
                    document_type.extractor.image_transformations
                    if document_type.extraction_type == ExtractionType.PLUGIN
                    else None
                ),
                "extraction_type": (
                    document_type.extraction_type
                    if document_type.extraction_type is not None
                    else ExtractionType.NON
                ),
                "llm_type": document_type.llm_type,
                "engine": document_type.engine,
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_output_exporting_service(self) -> list[dict[str, Any]]:
        return [
            {
                "document_type_id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_parsing_service(self) -> list[dict[str, Any]]:
        return [
            {
                "document_type_id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
                "command_channel": (
                    document_type.parsing_plugin.command_channel
                    if document_type.parsing_plugin
                    else None
                ),
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_enrichment_service(self) -> list[dict[str, str]]:
        return [
            {
                "document_type_id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_groups_service(self) -> list[dict[str, str]]:
        return [
            {
                "document_type_id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_high_sparrow_service(self) -> list[dict[str, Any]]:
        return [
            {
                "document_type_id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
                "fields": [
                    SerializedField.from_model(f).dict() for f in document_type.fields
                ],
            }
            for document_type in self.get_all_document_types()
        ]

    def get_document_types_for_additional_services(
        self, tenant_id: str
    ) -> list[dict[str, Any]]:
        return [
            {
                "id": document_type.id.id,
                "tenant_id": document_type.tenant.id,
                "name": document_type.name.name,
                "extraction_type": (
                    document_type.extraction_type.value
                    if document_type.extraction_type is not None
                    else None
                ),
                "created_at": document_type.created_at.isoformat().replace(
                    "+00:00", "Z"
                ),
                "description": document_type.description,
            }
            for document_type in self.find_document_types_by_tenant(tenant_id=tenant_id)
        ]

    def find_document_types_by_tenant(
        self,
        tenant_id: str | None = None,
        extraction_type: ExtractionType | None = None,
    ) -> list[DocumentType]:
        if not tenant_id:
            return []
        return self._document_type_repository.find_by_tenant(
            tenant_id=tenant_id, extraction_type=extraction_type
        )

    def find_document_type_by_id_for_tenant(
        self, document_type_id: str, tenant: str
    ) -> DocumentType:
        return self._document_type_repository.find_by_id_for_tenant(
            document_type_id=document_type_id, tenant=tenant
        )

    def update_document_type_with_prototype(
        self,
        prototype_id: str,
        tenant_id: str,
        language: str | None = None,
        engine: str | None = None,
        description: str | None = None,
    ) -> None:
        document_type = self.find_document_type_by_id_for_tenant(
            document_type_id=prototype_id, tenant=tenant_id
        )

        document_type.update_prototype_info(
            language=language,
            engine=engine,
            description=description,
        )

        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

    def delete_document_type(self, document_type_id: str, tenant_id: str) -> None:
        document_type = self._document_type_repository.find_by_id_for_tenant(
            document_type_id=document_type_id, tenant=tenant_id
        )

        self._check_document_type_has_documents(document_type)

        self._document_type_repository.delete(document_type)
        self._publish_events(document_type)

    def create_document_type_field(
        self,
        document_type_id: str,
        tenant_id: str,
        code: str,
        name: str,
        type_: FieldType,
        field_data: FieldData | None,
        required: bool,
        read_only: bool,
        confidential: bool,
        order: int = 0,
    ) -> Field:
        document_type = self.find_document_type_by_id_for_tenant(
            document_type_id=document_type_id, tenant=tenant_id
        )

        field = document_type.add_field(
            code=code,
            name=name,
            type_=type_,
            field_data=field_data,
            required=required,
            order=order,
            confidential=confidential,
            read_only=read_only,
        )

        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return field

    def update_document_type_field(
        self,
        document_type_id: str,
        tenant_id: str,
        code: str,
        name: str,
        type_: FieldType,
        field_data: FieldData | None,
        required: bool,
        read_only: bool,
        confidential: bool,
        order: int = 0,
    ) -> Field:
        document_type = self.find_document_type_by_id_for_tenant(
            document_type_id=document_type_id, tenant=tenant_id
        )

        field = document_type.update_field(
            code=code,
            name=name,
            type_=type_,
            field_data=field_data,
            required=required,
            order=order,
            confidential=confidential,
            read_only=read_only,
        )

        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return field

    def delete_document_type_field(
        self,
        document_type_id: str,
        tenant_id: str,
        field_code: str,
    ) -> None:
        document_type = self.find_document_type_by_id_for_tenant(
            document_type_id=document_type_id, tenant=tenant_id
        )
        document_type.delete_field(code=field_code)
        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

    def create_empty_document_type(
        self,
        name: str,
        tenant_id: str,
        description: str | None = None,
    ) -> DocumentType:
        document_type = self._find_or_create_document_type(name, tenant_id, description)
        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return document_type

    def attach_extractor(
        self,
        document_type_id: str,
        tenant_id: str,
        extraction_type: ExtractionType,
        language: str | None = None,
        engine: str | None = None,
        description: str | None = None,
        image_transformations: list[str] | None = None,
    ) -> DocumentType:
        document_type = self._document_type_repository.find_by_id_for_tenant(
            document_type_id=document_type_id,
            tenant=tenant_id,
        )
        if extraction_type == document_type.extraction_type:
            document_type.update_info(
                language=language,
                engine=engine,
                description=description,
                image_transformations=image_transformations,
            )
        else:
            self._set_extractor_for_document_type(
                document_type=document_type,
                extraction_type=extraction_type,
                language=language,
                engine=engine,
                description=description,
                image_transformations=image_transformations,
            )

        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return document_type

    def get_or_create_document_type(
        self, document_type_name: str, tenant_id: str
    ) -> DocumentType:
        document_type = self._find_or_create_document_type(
            document_type_name,
            tenant_id,
        )
        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return document_type

    def associate_document_type_with_llm(
        self,
        document_type_id: str,
        tenant_id: str,
        llm_type: str,
    ) -> DocumentType:
        document_type = self.find_document_type_by_id_for_tenant(
            document_type_id, tenant_id
        )
        document_type.associate_with_llm(llm_type)
        self._document_type_repository.save(document_type)
        self._publish_events(document_type)

        return document_type

    def _set_extractor_for_document_type(
        self,
        document_type: DocumentType,
        extraction_type: ExtractionType,
        language: str | None = None,
        engine: str | None = None,
        description: str | None = None,
        image_transformations: list[str] | None = None,
    ) -> None:
        extractor = ExtractorBuilder.of_type(extraction_type)

        if engine is not None:
            extractor = extractor.with_engine(engine)
        if language is not None:
            extractor = extractor.with_language(language)
        if image_transformations is not None:
            extractor = extractor.with_image_transformations(image_transformations)

        extractor = extractor.build()
        document_type.attach_extractor(extractor)
        document_type.update_info(description=description)

    def _create_document_type(
        self,
        a_document_type_name: str,
        a_tenant_id: str,
        description: str | None = None,
    ) -> DocumentType:
        if (
            self._document_type_repository.find_by_name_for_tenant(
                a_document_type_name, a_tenant_id
            )
            is not None
        ):
            raise DocumentTypeAlreadyExists(
                f"Document type with name {a_document_type_name} already exists."
            )

        return (
            DocumentTypeBuilder.with_name(a_document_type_name)
            .with_description(description)
            .for_tenant(a_tenant_id)
            .build()
        )

    def _find_or_create_document_type(
        self,
        a_document_type_name: str,
        a_tenant_id: str,
        description: str | None = None,
    ) -> DocumentType:
        document_type = self._document_type_repository.find_by_name_for_tenant(
            a_document_type_name, a_tenant_id
        )

        if document_type is None:
            document_type = (
                DocumentTypeBuilder.with_name(a_document_type_name)
                .for_tenant(a_tenant_id)
                .build()
            )

        document_type.update_info(description=description)

        return document_type

    def _find_document_types_of_ids(self, ids: set[str]) -> list[DocumentType]:
        return self._document_type_repository.get_all(
            filtering=DocumentTypeFiltering(ids=ids)
        )

    def _check_document_type_has_documents(self, document_type: DocumentType) -> None:
        if self._document_proxy.document_type_has_documents(document_type.id.id):
            raise DocumentTypeHasDocuments(
                f"Cannot delete document type. Reason: document type `{document_type.id.id}` has documents"
            )

    def _publish_events(self, document_type: DocumentType) -> None:
        if document_type.events:
            self._domain_event_publisher.publish(
                DOCUMENT_TYPE_DESTINATION,
                str(document_type.id),
                document_type.events,
            )

    def _update_extraction_fields(
        self,
        fields: list[ExtractionFieldData],
    ) -> None:
        document_types = self._find_document_types_of_ids(
            {field["document_type_id"] for field in fields}
        )

        for doc_type in document_types:
            doc_type.clear_fields()

        document_types_mapping = {dt.id(): dt for dt in document_types}

        for field in fields:
            if document_type := document_types_mapping.get(field["document_type_id"]):
                try:
                    document_type.add_field(
                        code=field["code"],
                        name=field["name"],
                        type_=FieldType(field["type"]),
                        field_data=(
                            FieldData(**field["description"])
                            if field["description"] is not None
                            else None
                        ),
                        required=field["required"],
                        order=field["order"] or 0,
                        confidential=field["confidential"],
                        read_only=field["read_only"],
                    )
                except Exception as err:
                    self._logger.error(
                        "Error occurred while syncing extraction fields. Error %s, field %s, document_type_id %s",
                        str(err),
                        field,
                        document_type.id(),
                    )

        self._document_type_repository.save_all(document_types)
