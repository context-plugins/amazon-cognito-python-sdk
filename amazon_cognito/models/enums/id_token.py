from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdToken(str, Enum):
    """A time unit for the value that you set in the IdTokenValidity parameter. The default IdTokenValidity time unit is
    hours. IdTokenValidity duration can range from five minutes to one day."""

    SECONDS = "seconds"
    MINUTES = "minutes"
    HOURS = "hours"
    DAYS = "days"

    __str__ = str.__str__


IdTokenOrStr: TypeAlias = Annotated[IdToken | str, open_enum_validator(IdToken)]
