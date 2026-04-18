import pytest

from deps_document_type.domain.exceptions import IllegalArgument
from deps_document_type.domain.model import DocumentTypeName


@pytest.mark.parametrize(
    "name,is_valid",
    (
        ("1", True),
        ("en", True),
        ("бе", True),
        ("钟希娜", True),
        ("Words with spaces", True),
        ("1234", True),
        ("snake_case", True),
        ("Words-with-dashes", True),
        ("Words-with-dashes and spaces", True),
        ("", False),
        (" ", False),
        ("-", False),
        ("%%$@", False),
        ("trailing space ", False),
        ("- Dash-started", False),
        ("Dash ended -", False),
        ("Multiple  Spaces", False),
        ("A + B", False),
        ("🐍", False),
    ),
)
def test_create_name__expected_result(name, is_valid):
    if is_valid:
        assert str(DocumentTypeName(name)) == name, f"Failed with {name = }"
    else:
        with pytest.raises(IllegalArgument):
            DocumentTypeName(name)
            assert False, f"Failed with {name = }"
