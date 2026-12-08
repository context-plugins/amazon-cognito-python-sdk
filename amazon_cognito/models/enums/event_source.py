from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventSource(str, Enum):
    """The source of events that your user pool sends for logging. To send error-level logs about user notification
    activity, set to userNotification. To send info-level logs about threat-protection user activity in user pools with
    the Plus feature plan, set to userAuthEvents."""

    USER_NOTIFICATION = "userNotification"
    USER_AUTH_EVENTS = "userAuthEvents"

    __str__ = str.__str__


EventSourceOrStr: TypeAlias = Annotated[EventSource | str, open_enum_validator(EventSource)]
