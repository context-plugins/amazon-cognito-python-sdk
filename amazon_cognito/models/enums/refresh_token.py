from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RefreshToken(str, Enum):
    """A time unit for the value that you set in the RefreshTokenValidity parameter. The default RefreshTokenValidity
    time unit is days. RefreshTokenValidity duration can range from 60 minutes to 10 years."""

    SECONDS = "seconds"
    MINUTES = "minutes"
    HOURS = "hours"
    DAYS = "days"

    __str__ = str.__str__


RefreshTokenOrStr: TypeAlias = Annotated[RefreshToken | str, open_enum_validator(RefreshToken)]
