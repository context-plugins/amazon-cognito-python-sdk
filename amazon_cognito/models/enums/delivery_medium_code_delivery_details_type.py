from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryMediumCodeDeliveryDetailsType(str, Enum):
    """The method that Amazon Cognito used to send the code."""

    SMS = "SMS"
    EMAIL = "EMAIL"

    __str__ = str.__str__


DeliveryMediumCodeDeliveryDetailsTypeOrStr: TypeAlias = Annotated[
    DeliveryMediumCodeDeliveryDetailsType | str, open_enum_validator(DeliveryMediumCodeDeliveryDetailsType)
]
