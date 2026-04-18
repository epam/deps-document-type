import factory
import factory.fuzzy as fuzzy

from deps_document_type.domain.model import DocumentTypeId, ExtractionType
from deps_document_type.domain.model.document_type.extractor import (
    Extractor,
    ExtractorBuilder,
)

from .fields import FieldFactory


class ExtractionPluginFactory(factory.Factory):
    class Meta:
        model = Extractor

    command_channel = factory.Faker("word")
    engine = fuzzy.FuzzyChoice(
        (None, "TESSERACT", "PADDLE_OCR", "EASY_OCR", "TESSERACT_EASY_OCR")
    )
    language = fuzzy.FuzzyChoice((None, "eng", "rus", "spa", "urk", "by"))
    fields = factory.LazyAttribute(
        lambda self: [
            FieldFactory(document_type_id=DocumentTypeId(), code=str(i))
            for i in range(self.n_fields)
        ]
    )
    image_transformations = [factory.Faker("word") for _ in range(5)]

    class Params:
        n_fields = factory.Iterator([1, 2, 3])

    @classmethod
    def create(cls, **kwargs) -> Extractor:
        return (
            ExtractorBuilder.of_type(ExtractionType.PLUGIN)
            .with_language(kwargs.get("language"))
            .with_engine(kwargs.get("engine"))
            .with_image_transformations(kwargs.get("image_transformations"))
            .add_command_channel(kwargs.get("command_channel"))
            .with_fields(kwargs.get("fields", []))
            .build()
        )
