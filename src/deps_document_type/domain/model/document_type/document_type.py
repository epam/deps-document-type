import datetime as dt
from typing import List, TypeVar

from deps_message_flow.events.common import DomainEvent

from ...exceptions import AttachmentConflict
from ...guards import Guard, ImmutableCheck, LengthCheck
from .document_type_id import DocumentTypeId
from .events import (
    DocumentTypeDeleted,
    DocumentTypeUpdated,
    ParsingPluginAttached,
    UnifierPluginAttached,
)
from .extraction_type import ExtractionType
from .extractor import Extractor, Field, FieldData
from .field_type import FieldType
from .name import DocumentTypeName
from .plugin import ParsingPlugin, UnifierPlugin
from .tenant import Tenant

T = TypeVar("T", bound=DomainEvent)

__all__ = ["DocumentType"]


class DocumentType:
    id = Guard[DocumentTypeId](DocumentTypeId, ImmutableCheck())
    name = Guard[DocumentTypeName](DocumentTypeName, ImmutableCheck())
    tenant = Guard[Tenant](Tenant, ImmutableCheck())

    unifier_plugin = Guard[UnifierPlugin](UnifierPlugin, ImmutableCheck())
    parsing_plugin = Guard[ParsingPlugin](ParsingPlugin)
    extractor = Guard[Extractor](Extractor)

    created_at = Guard[dt.datetime](dt.datetime, ImmutableCheck())
    description = Guard[str](str, LengthCheck(max_length=100))
    llm_type = Guard[str](str, LengthCheck(min_length=3, max_length=100))

    def __init__(
        self,
        id_: DocumentTypeId,
        name: DocumentTypeName,
        tenant: Tenant,
        extractor: Extractor,
        *,
        description: str | None = None,
        llm_type: str | None = None,
        created_at: dt.datetime | None = None,
        events: List[T] | None = None,
    ) -> None:
        self.id = id_
        self.name = name
        self.tenant = tenant
        self.created_at = created_at or dt.datetime.now(dt.timezone.utc)

        self.extractor = extractor

        if description is not None:
            self.description = description
        if llm_type is not None:
            self.llm_type = llm_type

        self._events = events if events is not None else []

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DocumentType):
            raise ValueError("Cannot compare objects with different types.")

        return self.id == other.id

    @property
    def extraction_type(self) -> ExtractionType | None:
        return self.extractor.extraction_type

    @property
    def events(self) -> List[T]:
        return self._events

    @property
    def fields(self) -> list[Field]:
        return self.extractor.fields

    @property
    def command_channel(self) -> str:
        return f"{self.name.name}-{self.tenant.id}"

    @property
    def engine(self) -> str | None:
        return self.extractor.engine

    def has_field_with_code(self, code: str) -> bool:
        return self.extractor.has_field_with_code(code)

    def find_field_by_code(self, code: str) -> Field | None:
        return self.extractor.find_field_by_code(code)

    def attach_unifier_plugin(self) -> UnifierPlugin:
        if self.unifier_plugin is None:
            self.unifier_plugin = UnifierPlugin(self.command_channel)
            self.events.append(
                UnifierPluginAttached(
                    document_type=str(self.id),
                    command_channel=self.unifier_plugin.command_channel,
                )
            )

        return self.unifier_plugin

    def attach_parsing_plugin(self) -> ParsingPlugin:
        if self.parsing_plugin is None:
            self.parsing_plugin = ParsingPlugin(self.command_channel)
            self.events.append(
                ParsingPluginAttached(
                    document_type=str(self.id),
                    command_channel=self.parsing_plugin.command_channel,
                )
            )

        return self.parsing_plugin

    def attach_extractor(
        self,
        new_extractor: Extractor,
    ) -> Extractor:
        if self.extraction_type not in {None, new_extractor.extraction_type}:
            raise AttachmentConflict(
                f"Cannot attach {new_extractor.extraction_type} extractor. Other not NON Extractor is already attached!",
            )

        if new_extractor.extraction_type == ExtractionType.PLUGIN:
            new_extractor = new_extractor.create_updated(
                command_channel=self.command_channel
            )

        if self.extractor != new_extractor:
            self.extractor = new_extractor

        return self.extractor

    def delete(self) -> None:
        self._events.append(
            DocumentTypeDeleted(document_type=self.id.id, tenant=self.tenant.id),
        )

    def update_info(
        self,
        language: str | None = None,
        engine: str | None = None,
        description: str | None = None,
        image_transformations: list[str] | None = None,
    ) -> None:
        if description is not None:
            self.description = description

        if any(
            update_element is not None
            for update_element in (language, engine, image_transformations)
        ):
            self.extractor = self.extractor.create_updated(
                language=language,
                engine=engine,
                image_transformations=image_transformations,
            )

    def update_prototype_info(
        self,
        language: str | None = None,
        engine: str | None = None,
        description: str | None = None,
    ) -> None:
        self.update_info(language=language, engine=engine, description=description)
        self._add_document_type_updated_event()

    def associate_with_llm(self, llm_type: str) -> None:
        self.llm_type = llm_type
        self._add_document_type_updated_event()

    def add_field(
        self,
        code: str,
        name: str,
        type_: FieldType,
        field_data: FieldData | None,
        required: bool,
        order: int,
        confidential: bool,
        read_only: bool,
    ) -> Field:
        return self.extractor.add_field(
            code=code,
            document_type_id=self.id,
            name=name,
            required=required,
            type_=type_,
            field_data=field_data,
            order=order,
            confidential=confidential,
            read_only=read_only,
        )

    def update_field(
        self,
        code: str,
        name: str,
        type_: FieldType,
        field_data: FieldData | None,
        required: bool,
        order: int,
        confidential: bool,
        read_only: bool,
    ) -> Field:
        return self.extractor.update_field(
            code=code,
            name=name,
            type_=type_,
            field_data=field_data,
            required=required,
            order=order,
            confidential=confidential,
            read_only=read_only,
        )

    def delete_field(self, code: str) -> None:
        self.extractor.delete_field(code=code)

    def clear_fields(self) -> None:
        self.extractor.clear_fields()

    def _add_document_type_updated_event(self) -> None:
        self._events.append(
            DocumentTypeUpdated(
                document_type=self.id(),
                tenant=self.tenant.id,
                llm_type=self.llm_type,
                engine=self.engine,
            ),
        )
