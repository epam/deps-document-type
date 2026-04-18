from sqlalchemy import Column, DateTime, String, Table, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB

from deps_document_type.extras.datasource import metadata

document_type_table = Table(
    "document_type",
    metadata,
    Column("id", String, primary_key=True),
    Column("name", String, nullable=False, index=True),
    Column("tenant", String, nullable=False),
    Column("unifier_plugin", JSONB, nullable=True),
    Column("extraction_plugin", JSONB, nullable=True),
    Column("parsing_plugin", JSONB, nullable=True),
    Column("template", JSONB, nullable=True),
    Column("prototype", JSONB, nullable=True),
    Column("azure_cloud_extractor", JSONB, nullable=True),
    Column("non_extractor", JSONB, nullable=True),
    Column("description", String(100)),
    Column("created_at", DateTime, nullable=False),
    Column("llm_type", String(100), nullable=True),
    UniqueConstraint("name", "tenant", name="unique_document_type_name_tenant"),
)
