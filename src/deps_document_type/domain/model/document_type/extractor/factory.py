from .builder import *
from .extractor import *

__all__ = ["ExtractorFactory"]


class ExtractorFactory:
    @staticmethod
    def make_empty_extractor() -> Extractor:
        return ExtractorBuilder.of_type(None).with_fields([]).build()
