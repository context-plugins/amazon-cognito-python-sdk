from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceRememberedStatus(str, Enum):
    """To enable device authentication with the specified device, set to remembered.To disable, set to
    not_remembered."""

    REMEMBERED = "remembered"
    NOT_REMEMBERED = "not_remembered"

    __str__ = str.__str__


DeviceRememberedStatusOrStr: TypeAlias = Annotated[
    DeviceRememberedStatus | str, open_enum_validator(DeviceRememberedStatus)
]
