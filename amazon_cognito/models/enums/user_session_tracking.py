from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserSessionTracking(str, Enum):
    """Indicates whether session tracking is enabled for the user pool."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


UserSessionTrackingOrStr: TypeAlias = Annotated[UserSessionTracking | str, open_enum_validator(UserSessionTracking)]
