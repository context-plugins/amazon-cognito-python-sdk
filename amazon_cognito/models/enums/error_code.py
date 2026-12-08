from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """The error code indicating the type of error that occurred."""

    ACCESS_DENIED = "AccessDenied"
    INTERNAL_SERVER_ERROR = "InternalServerError"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
