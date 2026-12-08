from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The role mapping type. Token will use cognito:roles and cognito:preferred_role claims from the Cognito identity
    provider token to map groups to roles. Rules will attempt to match claims from the token to map to a role."""

    TOKEN = "Token"
    RULES = "Rules"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
