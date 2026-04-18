from ..extraction_type import ExtractionType
from .extractor import Extractor
from .field import Field

__all__ = ["ExtractorBuilder"]


class ExtractorBuilder:
    def __init__(self, extractor_type: ExtractionType) -> None:
        self._extractor_type = extractor_type
        self._fields: list[Field] = []
        self._command_channel: str | None = None
        self._engine: str | None = None
        self._language: str | None = None
        self._image_transformations: list[str] | None = None
        self._prebuilt_extractor: Extractor | None = None

    @classmethod
    def of_type(cls, type_: ExtractionType | None) -> "ExtractorBuilder":
        # For the outer world Non-Extractors have `None` type,
        # but internally, in this subdomain we use `ExtractionType.NON` for it;
        return cls(type_ or ExtractionType.NON)

    def add_command_channel(self, command_channel: str) -> "ExtractorBuilder":
        self._command_channel = command_channel
        return self

    def with_engine(self, engine: str | None = None) -> "ExtractorBuilder":
        self._engine = engine
        return self

    def with_language(self, language: str | None = None) -> "ExtractorBuilder":
        self._language = language
        return self

    def with_image_transformations(
        self, image_transformations: list[str] | None = None
    ) -> "ExtractorBuilder":
        self._image_transformations = image_transformations
        return self

    def with_fields(self, fields: list[Field]) -> "ExtractorBuilder":
        self._fields = fields
        return self

    def build(self) -> Extractor:
        return Extractor(
            type_=self._extractor_type,
            engine=self._engine if self._engine else None,
            language=self._language if self._language else None,
            command_channel=self._command_channel if self._command_channel else None,
            fields=self._fields,
            image_transformations=(
                self._image_transformations if self._image_transformations else None
            ),
        )
