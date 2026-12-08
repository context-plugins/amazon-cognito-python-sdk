from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchType(str, Enum):
    """The match condition that specifies how closely the claim value in the IdP token must match Value."""

    EQUALS = "Equals"
    CONTAINS = "Contains"
    STARTS_WITH = "StartsWith"
    NOT_EQUAL = "NotEqual"

    __str__ = str.__str__


MatchTypeOrStr: TypeAlias = Annotated[MatchType | str, open_enum_validator(MatchType)]
