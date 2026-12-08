from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventFilter(str, Enum):
    SIGN_IN = "SIGN_IN"
    PASSWORD_CHANGE = "PASSWORD_CHANGE"
    SIGN_UP = "SIGN_UP"

    __str__ = str.__str__


EventFilterOrStr: TypeAlias = Annotated[EventFilter | str, open_enum_validator(EventFilter)]
