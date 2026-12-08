from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevel(str, Enum):
    """The errorlevel selection of logs that a user pool sends for detailed activity logging. To send userNotification
    activity with information about message delivery, choose ERROR with CloudWatchLogsConfiguration. To send
    userAuthEvents activity with user logs from threat protection with the Plus feature plan, choose INFO with one of
    CloudWatchLogsConfiguration, FirehoseConfiguration, or S3Configuration."""

    ERROR = "ERROR"
    INFO = "INFO"

    __str__ = str.__str__


LogLevelOrStr: TypeAlias = Annotated[LogLevel | str, open_enum_validator(LogLevel)]
