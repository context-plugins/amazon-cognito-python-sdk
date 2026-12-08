from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamingStatus(str, Enum):
    """Status of the Cognito streams. Valid values are: ENABLED - Streaming of updates to identity pool is enabled.
    DISABLED - Streaming of updates to identity pool is disabled. Bulk publish will also fail if StreamingStatus is
    DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StreamingStatusOrStr: TypeAlias = Annotated[StreamingStatus | str, open_enum_validator(StreamingStatus)]
