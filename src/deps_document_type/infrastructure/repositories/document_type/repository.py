from typing import Sequence

from sqlalchemy import Column, Row, Select, and_, delete, select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.engine.base import Connection
from sqlalchemy.engine.cursor import CursorResult
from sqlalchemy.orm import Query

from deps_document_type.domain.exceptions import NotFoundError
from deps_document_type.domain.model import (
    DocumentType,
    DocumentTypeFiltering,
    DocumentTypeId,
    DocumentTypeName,
    ExtractionType,
    IDocumentTypeRepository,
    Tenant,
)
from deps_document_type.extras.datasource import Database

from ...tables import document_type_table
from .mapper import DocumentTypeMapper


class DocumentTypeRepository(IDocumentTypeRepository):
    def __init__(self, database: Database):
        self.db = database

    @property
    def document_type_columns(self) -> list[Column]:
        return [
            document_type_table.c.id,
            document_type_table.c.name,
            document_type_table.c.tenant,
            document_type_table.c.unifier_plugin,
            document_type_table.c.extraction_plugin,
            document_type_table.c.parsing_plugin,
            document_type_table.c.template,
            document_type_table.c.prototype,
            document_type_table.c.azure_cloud_extractor,
            document_type_table.c.non_extractor,
            document_type_table.c.description,
            document_type_table.c.created_at,
            document_type_table.c.llm_type,
        ]

    def get_all(
        self, filtering: DocumentTypeFiltering | None = None
    ) -> list[DocumentType]:
        query = select(*self.document_type_columns)

        if filtering:
            query = self._apply_filtering(query, filtering)

        with self.db.connection() as conn:
            rows: Sequence[Row] = conn.execute(query).fetchall()

        return [DocumentTypeMapper.from_row(row) for row in rows]

    def find_by_name_for_tenant(
        self, a_document_type_name: str, a_tenant: str
    ) -> DocumentType | None:
        document_type_name, tenant = DocumentTypeName(a_document_type_name), Tenant(
            a_tenant
        )
        query = select(*self.document_type_columns).where(
            and_(
                document_type_table.c.tenant == tenant.id,
                document_type_table.c.name == document_type_name.name,
            )
        )

        with self.db.connection() as conn:
            rows: CursorResult = conn.execute(query)

            if rows.rowcount < 1:
                return None

            return DocumentTypeMapper.from_row(rows.first())

    def find_by_id_for_tenant(self, document_type_id: str, tenant: str) -> DocumentType:
        query = select(*self.document_type_columns).where(
            and_(
                document_type_table.c.tenant == tenant,
                document_type_table.c.id == document_type_id,
            )
        )

        with self.db.connection() as conn:
            rows: CursorResult = conn.execute(query)

            if rows.rowcount < 1:
                raise NotFoundError(
                    f"Document type with id {document_type_id} not found."
                )

            return DocumentTypeMapper.from_row(rows.first())

    def find_by_tenant(
        self, tenant_id: str, extraction_type: ExtractionType | None = None
    ) -> list[DocumentType]:
        tenant = Tenant(tenant_id)
        query = select(*self.document_type_columns).where(
            document_type_table.c.tenant == tenant.id
        )

        if extraction_type:
            query = self._apply_filter(query, extraction_type)

        query = query.order_by(document_type_table.c.created_at.desc())

        with self.db.connection() as conn:
            rows: CursorResult = conn.execute(query).fetchall()

        return [DocumentTypeMapper.from_row(row) for row in rows]

    def save(self, document_type: DocumentType) -> None:
        raw_document_type = DocumentTypeMapper.to_dict(document_type)

        with self.db.connection() as conn:
            stored_document_type = self._find_by_id(conn, document_type.id)
            if stored_document_type is None:
                self._store_new(conn, raw_document_type)
            else:
                self._update_stored(
                    conn,
                    raw_document_type,
                    DocumentTypeMapper.to_dict(stored_document_type),
                )

    def save_all(self, document_types: list[DocumentType]) -> None:
        if not document_types:
            return

        raw_document_types = [DocumentTypeMapper.to_dict(dt) for dt in document_types]

        insert_query = insert(document_type_table).values(raw_document_types)
        save_query = insert_query.on_conflict_do_update(
            constraint=document_type_table.primary_key,
            set_=dict(insert_query.excluded),
        )

        with self.db.connection() as conn:
            conn.execute(save_query)

    def delete(self, document_type: DocumentType) -> None:
        query = delete(document_type_table).where(
            and_(
                document_type_table.c.tenant == document_type.tenant.id,
                document_type_table.c.id == document_type.id.id,
            )
        )
        with self.db.connection() as conn:
            conn.execute(query)
            document_type.delete()

    def _find_by_id(
        self, connection: Connection, document_type_id: DocumentTypeId
    ) -> DocumentType | None:
        select_id_query = select(*self.document_type_columns).where(
            document_type_table.c.id == document_type_id.id
        )
        rows: CursorResult = connection.execute(select_id_query)

        if rows.rowcount < 1:
            return None

        return DocumentTypeMapper.from_row(rows.first())

    def _store_new(self, connection: Connection, document_type: dict[str, str]) -> None:
        insert_query = insert(document_type_table).values(**document_type)
        connection.execute(insert_query)

    def _update_stored(
        self, connection: Connection, updated: dict[str, str], stored: dict[str, str]
    ) -> None:
        diff = DocumentTypeMapper.find_difference(updated, stored)

        update_query = (
            update(document_type_table)
            .where(document_type_table.c.id == updated.get("id"))
            .values(**diff)
        )

        if diff:
            connection.execute(update_query)

    @staticmethod
    def _apply_filter(query: Select, extraction_type: ExtractionType | None) -> Select:
        if extraction_type == ExtractionType.PLUGIN:
            query = query.where(
                and_(
                    document_type_table.c.extraction_plugin.isnot(None),
                    document_type_table.c.extraction_plugin != "null",
                )
            )
        if extraction_type == ExtractionType.TEMPLATE:
            query = query.where(
                and_(
                    document_type_table.c.template.isnot(None),
                    document_type_table.c.template != "null",
                )
            )
        if extraction_type == ExtractionType.PROTOTYPE:
            query = query.where(
                and_(
                    document_type_table.c.prototype.isnot(None),
                    document_type_table.c.prototype != "null",
                )
            )
        if extraction_type is None:
            query = query.where(
                and_(
                    document_type_table.c.non_extractor.isnot(None),
                    document_type_table.c.non_extractor != "null",
                )
            )

        return query

    @staticmethod
    def _apply_filtering(query: Query, filtering: DocumentTypeFiltering) -> Query:
        if filtering.ids is not None:
            query = query.where(document_type_table.c.id.in_(filtering.ids))

        return query
