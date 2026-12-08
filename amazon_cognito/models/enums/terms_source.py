from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TermsSource(str, Enum):
    """This parameter is reserved for future use and currently accepts only one value."""

    LINK = "LINK"

    __str__ = str.__str__


TermsSourceOrStr: TypeAlias = Annotated[TermsSource | str, open_enum_validator(TermsSource)]
