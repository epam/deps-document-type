from functools import partial
from itertools import chain, zip_longest

import pytest

from deps_document_type.domain.model import FieldType
from tests.factories import FieldFactory, ListFieldDataFactory

__all__ = ["field_entity_factory", "field_entity"]


@pytest.fixture(
    params=chain(
        zip_longest(
            (
                FieldType.STRING,
                FieldType.ENUM,
                FieldType.CHECKMARK,
                FieldType.DICT,
                FieldType.TABLE,
            ),
            (),
            fillvalue=None,
        ),
        zip_longest(
            (),
            (
                FieldType.STRING,
                FieldType.ENUM,
                FieldType.CHECKMARK,
                FieldType.DICT,
                FieldType.TABLE,
            ),
            fillvalue=FieldType.LIST,
        ),
    )
)
def field_entity_factory(request):
    # Was added to create all types of possible fields in each test
    base_type, sub_type = request.param
    build_by_field = partial(FieldFactory.build, field_type=base_type)
    if base_type == FieldType.LIST:
        field_data = ListFieldDataFactory.build(base_type=sub_type)
        build_by_field = partial(build_by_field, field_data=field_data)
    return build_by_field


@pytest.fixture
def field_entity(field_entity_factory):
    return field_entity_factory()
