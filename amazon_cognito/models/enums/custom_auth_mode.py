from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomAuthMode(str, Enum):
    """The operating mode of threat protection in custom authentication with Custom authentication challenge Lambda
    triggers."""

    AUDIT = "AUDIT"
    ENFORCED = "ENFORCED"

    __str__ = str.__str__


CustomAuthModeOrStr: TypeAlias = Annotated[CustomAuthMode | str, open_enum_validator(CustomAuthMode)]
