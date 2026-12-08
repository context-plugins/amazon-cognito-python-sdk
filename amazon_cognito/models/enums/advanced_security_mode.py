from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdvancedSecurityMode(str, Enum):
    """The operating mode of threat protection for standard authentication types in your user pool, including
    username-password and secure remote password (SRP) authentication."""

    OFF = "OFF"
    AUDIT = "AUDIT"
    ENFORCED = "ENFORCED"

    __str__ = str.__str__


AdvancedSecurityModeOrStr: TypeAlias = Annotated[AdvancedSecurityMode | str, open_enum_validator(AdvancedSecurityMode)]
