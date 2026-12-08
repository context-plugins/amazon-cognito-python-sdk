from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventResponse(str, Enum):
    """The event response."""

    PASS = "Pass"
    FAIL = "Fail"
    IN_PROGRESS = "InProgress"

    __str__ = str.__str__


EventResponseOrStr: TypeAlias = Annotated[EventResponse | str, open_enum_validator(EventResponse)]
