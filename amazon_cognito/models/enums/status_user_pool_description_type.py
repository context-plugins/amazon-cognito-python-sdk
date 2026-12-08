from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUserPoolDescriptionType(str, Enum):
    """The user pool status."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


StatusUserPoolDescriptionTypeOrStr: TypeAlias = Annotated[
    StatusUserPoolDescriptionType | str, open_enum_validator(StatusUserPoolDescriptionType)
]
