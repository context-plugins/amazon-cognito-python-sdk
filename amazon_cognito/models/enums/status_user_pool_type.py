from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUserPoolType(str, Enum):
    """This parameter is no longer used."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


StatusUserPoolTypeOrStr: TypeAlias = Annotated[StatusUserPoolType | str, open_enum_validator(StatusUserPoolType)]
