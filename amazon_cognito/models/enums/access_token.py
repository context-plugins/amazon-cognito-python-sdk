from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessToken(str, Enum):
    """A time unit for the value that you set in the AccessTokenValidity parameter. The default AccessTokenValidity time
    unit is hours. AccessTokenValidity duration can range from five minutes to one day."""

    SECONDS = "seconds"
    MINUTES = "minutes"
    HOURS = "hours"
    DAYS = "days"

    __str__ = str.__str__


AccessTokenOrStr: TypeAlias = Annotated[AccessToken | str, open_enum_validator(AccessToken)]
