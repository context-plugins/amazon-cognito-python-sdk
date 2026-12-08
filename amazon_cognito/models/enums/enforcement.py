from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Enforcement(str, Enum):
    """This parameter is reserved for future use and currently accepts only one value."""

    NONE = "NONE"

    __str__ = str.__str__


EnforcementOrStr: TypeAlias = Annotated[Enforcement | str, open_enum_validator(Enforcement)]
