from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryMedium(str, Enum):
    """The delivery medium to send the MFA code. You can use this parameter to set only the SMS delivery medium
    value."""

    SMS = "SMS"
    EMAIL = "EMAIL"

    __str__ = str.__str__


DeliveryMediumOrStr: TypeAlias = Annotated[DeliveryMedium | str, open_enum_validator(DeliveryMedium)]
