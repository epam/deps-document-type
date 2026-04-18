import random
import string
from uuid import uuid4

import factory
import factory.fuzzy as fuzzy
from faker import Faker

from deps_document_type.domain.model import CharType, FieldType
from deps_document_type.domain.model.document_type import DocumentTypeId
from deps_document_type.domain.model.document_type.extractor.field import (
    DateFieldData,
    DictFieldData,
    EnumFieldData,
    Field,
    ListFieldData,
    StringFieldData,
    TableColumnData,
    TableFieldData,
)

fake = Faker()


class StringFieldDataFactory(factory.Factory):
    class Meta:
        model = StringFieldData

    char_type = fuzzy.FuzzyChoice((None, *list(CharType)))
    char_whitelist = fuzzy.FuzzyChoice((None, *string.ascii_lowercase))
    char_blacklist = fuzzy.FuzzyChoice((None, *string.ascii_lowercase))
    display_char_limit = fuzzy.FuzzyInteger(0, 10)


class EnumFieldDataFactory(factory.Factory):
    class Meta:
        model = EnumFieldData

    options = factory.LazyFunction(
        lambda: [fake.name() for _ in range(random.randint(0, 3))]
    )


class DateFieldDataFactory(factory.Factory):
    class Meta:
        model = DateFieldData

    format = fuzzy.FuzzyChoice(("%d.%m.%Y", "%d/%m/%Y", "%m.%d.%Y"))
    display_char_limit = fuzzy.FuzzyInteger(0, 10)


class DictFieldDataFactory(factory.Factory):
    class Meta:
        model = DictFieldData

    key_type = FieldType.STRING
    key_data = fuzzy.FuzzyChoice((None, StringFieldDataFactory.build()))
    value_type = FieldType.STRING
    value_data = fuzzy.FuzzyChoice((None, StringFieldDataFactory.build()))


class TableColumnDataFactory(factory.Factory):
    class Meta:
        model = TableColumnData

    title = factory.Faker("word")
    column_type = FieldType.STRING
    column_data = fuzzy.FuzzyChoice((None, StringFieldDataFactory.build()))


class TableFieldDataFactory(factory.Factory):
    class Meta:
        model = TableFieldData

    columns = factory.LazyFunction(lambda: [TableColumnDataFactory()])


class ListFieldDataFactory(factory.Factory):
    class Meta:
        model = ListFieldData

    base_type = fuzzy.FuzzyChoice(
        (
            FieldType.STRING,
            FieldType.ENUM,
            FieldType.CHECKMARK,
            FieldType.DICT,
            FieldType.TABLE,
            FieldType.DATE,
        )
    )

    @factory.lazy_attribute
    def base_type_data(self):
        if self.base_type == FieldType.STRING:
            return StringFieldDataFactory()
        if self.base_type == FieldType.DICT:
            return DictFieldDataFactory()
        if self.base_type == FieldType.TABLE:
            return TableFieldDataFactory()
        if self.base_type == FieldType.ENUM:
            return EnumFieldDataFactory()
        if self.base_type == FieldType.DATE:
            return DateFieldDataFactory()
        return None


class DocumentTypeIdFactory(factory.Factory):
    class Meta:
        model = DocumentTypeId

    id = uuid4().hex


class FieldFactory(factory.Factory):
    class Meta:
        model = Field

    code = factory.Sequence(lambda n: fake.word() + str(n))
    document_type_id = DocumentTypeId()
    name = factory.Faker("text", max_nb_chars=16)
    field_type = fuzzy.FuzzyChoice(FieldType)
    order = factory.Faker("random_int")
    required = factory.Faker("pybool")
    confidential = factory.Faker("pybool")
    read_only = factory.Faker("pybool")

    @factory.lazy_attribute
    def field_data(self):
        if self.field_type == FieldType.STRING:
            return StringFieldDataFactory()
        if self.field_type == FieldType.DICT:
            return DictFieldDataFactory()
        if self.field_type == FieldType.TABLE:
            return TableFieldDataFactory()
        if self.field_type == FieldType.LIST:
            return ListFieldDataFactory()
        if self.field_type == FieldType.ENUM:
            return EnumFieldDataFactory()
        if self.field_type == FieldType.DATE:
            return DateFieldDataFactory()

        return None
