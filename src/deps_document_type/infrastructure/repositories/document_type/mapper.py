from typing import Any

from sqlalchemy import Row

from deps_document_type.domain.model import (
    DocumentType,
    DocumentTypeId,
    DocumentTypeName,
    ExtractionType,
    Extractor,
    ExtractorFactory,
    Field,
    FieldType,
    ParsingPlugin,
    Tenant,
    UnifierPlugin,
)


class PluginMapper:
    @staticmethod
    def unifier_to_json(plugin: UnifierPlugin) -> dict[str, str]:
        return {"command_channel": plugin.command_channel}

    @staticmethod
    def unifier_from_json(plugin: dict[str, str]) -> UnifierPlugin:
        return UnifierPlugin(**plugin)

    @staticmethod
    def parsing_to_json(plugin: ParsingPlugin) -> dict[str, str]:
        return {"command_channel": plugin.command_channel}

    @staticmethod
    def parsing_from_json(plugin: dict[str, str]) -> ParsingPlugin:
        return ParsingPlugin(**plugin)


class ExtractorMapper:
    @staticmethod
    def extractor_to_json(extractor: Extractor) -> dict[str, Any]:
        return {
            "command_channel": extractor.command_channel,
            "engine": extractor.engine,
            "language": extractor.language,
            "image_transformations": extractor.image_transformations,
            "fields": [FieldMapper.field_to_dict(field) for field in extractor.fields],
        }

    @staticmethod
    def extractor_from_dict(
        of_type: ExtractionType, raw_extractor: dict[str, Any]
    ) -> Extractor:
        return Extractor(
            type_=of_type,
            command_channel=raw_extractor.get("command_channel"),
            engine=raw_extractor.get("engine"),
            language=raw_extractor.get("language"),
            image_transformations=raw_extractor.get("image_transformations"),
            fields=[
                FieldMapper.field_from_dict(field) for field in raw_extractor["fields"]
            ],
        )


class FieldMapper:
    @staticmethod
    def field_to_dict(field: Field) -> dict[str, Any]:
        return {
            "code": field.code,
            "document_type_id": field.document_type_id.id,
            "name": field.name,
            "required": field.required,
            "order": field.order,
            "field_type": field.field_type.value,
            "field_data": field.field_data,
            "confidential": field.confidential,
            "read_only": field.read_only,
        }

    @staticmethod
    def field_from_dict(field: dict[str, Any]):
        return Field(
            code=field["code"],
            document_type_id=DocumentTypeId(field["document_type_id"]),
            required=field["required"],
            order=field["order"],
            name=field["name"],
            field_type=FieldType(field["field_type"]),
            field_data=field.get("field_data"),
            confidential=field.get("confidential", False),
            read_only=field.get("read_only", False),
        )


class DocumentTypeMapper:
    extractor_dict_key_map = {
        ExtractionType.PLUGIN: "extraction_plugin",
        ExtractionType.TEMPLATE: "template",
        ExtractionType.PROTOTYPE: "prototype",
        ExtractionType.AZURE_CLOUD_EXTRACTOR: "azure_cloud_extractor",
        None: "non_extractor",
    }

    @staticmethod
    def to_dict(document_type: DocumentType) -> dict[str, Any]:
        unifier_plugin = (
            PluginMapper.unifier_to_json(document_type.unifier_plugin)
            if document_type.unifier_plugin is not None
            else None
        )
        parsing_plugin = (
            PluginMapper.parsing_to_json(document_type.parsing_plugin)
            if document_type.parsing_plugin
            else None
        )

        extractor_dict: dict[str, Any] | None = {
            DocumentTypeMapper.extractor_dict_key_map[
                document_type.extraction_type
            ]: ExtractorMapper.extractor_to_json(document_type.extractor)
        }

        return {
            "id": str(document_type.id),
            "name": str(document_type.name),
            "tenant": document_type.tenant.id,
            "unifier_plugin": unifier_plugin,
            "extraction_plugin": extractor_dict.get("extraction_plugin"),
            "parsing_plugin": parsing_plugin,
            "template": extractor_dict.get("template"),
            "prototype": extractor_dict.get("prototype"),
            "azure_cloud_extractor": extractor_dict.get("azure_cloud_extractor"),
            "non_extractor": extractor_dict.get("non_extractor"),
            "description": document_type.description,
            "created_at": document_type.created_at,
            "llm_type": document_type.llm_type,
        }

    @staticmethod
    def from_row(dt_row: Row) -> DocumentType:
        dt = DocumentType(
            id_=DocumentTypeId(dt_row.id),
            name=DocumentTypeName(dt_row.name),
            tenant=Tenant(dt_row.tenant),
            extractor=DocumentTypeMapper.form_extractor_from_row(dt_row),
            description=dt_row.description,
            created_at=dt_row.created_at,
            llm_type=dt_row.llm_type,
        )

        if dt_row.unifier_plugin is not None:
            dt.unifier_plugin = PluginMapper.unifier_from_json(dt_row.unifier_plugin)

        if dt_row.parsing_plugin is not None:
            dt.parsing_plugin = PluginMapper.parsing_from_json(
                dt_row.parsing_plugin,
            )

        return dt

    @staticmethod
    def form_extractor_from_row(dt_row: Row) -> Extractor:
        try:
            extractor_type = next(
                type_
                for type_, key in DocumentTypeMapper.extractor_dict_key_map.items()
                if getattr(dt_row, key) is not None
            )
            return ExtractorMapper.extractor_from_dict(
                of_type=extractor_type or ExtractionType.NON,
                raw_extractor=getattr(
                    dt_row, DocumentTypeMapper.extractor_dict_key_map[extractor_type]
                ),
            )

        except StopIteration:
            return ExtractorFactory.make_empty_extractor()

    @staticmethod
    def find_difference(
        updated: dict[str, str], stored: dict[str, str]
    ) -> dict[str, str]:
        difference = {}
        updated_unifier_plugin, stored_unifier_plugin = updated.get(
            "unifier_plugin"
        ), stored.get("unifier_plugin")
        updated_parsing_plugin, stored_parsing_plugin = updated.get(
            "parsing_plugin"
        ), stored.get("parsing_plugin")
        updated_extraction_plugin, stored_extraction_plugin = updated.get(
            "extraction_plugin"
        ), stored.get("extraction_plugin")
        updated_template, stored_template = updated.get("template"), stored.get(
            "template"
        )
        updated_prototype, stored_prototype = updated.get("prototype"), stored.get(
            "prototype"
        )
        updated_azure_cloud_extractor, stored_azure_cloud_extractor = updated.get(
            "azure_cloud_extractor"
        ), stored.get("azure_cloud_extractor")
        updated_non_extractor, stored_non_extractor = updated.get(
            "non_extractor"
        ), stored.get("non_extractor")
        updated_description, stored_description = updated.get(
            "description"
        ), stored.get("description")
        updated_llm_type, stored_llm_type = updated.get("llm_type"), stored.get(
            "llm_type"
        )

        if (
            updated_unifier_plugin is not None
            and updated_unifier_plugin != stored_unifier_plugin
        ):
            difference.update({"unifier_plugin": updated_unifier_plugin})
        if (
            updated_parsing_plugin is not None
            and updated_parsing_plugin != stored_parsing_plugin
        ):
            difference.update({"parsing_plugin": updated_parsing_plugin})
        if (
            updated_extraction_plugin is not None
            and updated_extraction_plugin != stored_extraction_plugin
        ):
            difference.update({"extraction_plugin": updated_extraction_plugin})
        if updated_template is not None and updated_template != stored_template:
            difference.update({"template": updated_template})

        if updated_prototype is not None and updated_prototype != stored_prototype:
            difference.update({"prototype": updated_prototype})
        if (
            updated_azure_cloud_extractor is not None
            and updated_azure_cloud_extractor != stored_azure_cloud_extractor
        ):
            difference.update({"azure_cloud_extractor": updated_azure_cloud_extractor})
        if (
            updated_non_extractor is not None
            and updated_non_extractor != stored_non_extractor
        ):
            difference.update({"non_extractor": updated_non_extractor})

        if (
            updated_description is not None
            and updated_description != stored_description
        ):
            difference["description"] = updated_description

        if updated_llm_type is not None and updated_llm_type != stored_llm_type:
            difference["llm_type"] = updated_llm_type

        return difference
