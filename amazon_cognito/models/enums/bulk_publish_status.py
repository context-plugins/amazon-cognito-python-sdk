from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BulkPublishStatus(str, Enum):
    """Status of the last bulk publish operation, valid values are: NOT_STARTED - No bulk publish has been requested for
    this identity pool IN_PROGRESS - Data is being published to the configured stream SUCCEEDED - All data for the
    identity pool has been published to the configured stream FAILED - Some portion of the data has failed to publish,
    check FailureMessage for the cause."""

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


BulkPublishStatusOrStr: TypeAlias = Annotated[BulkPublishStatus | str, open_enum_validator(BulkPublishStatus)]
