from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesiredDeliveryMedium(str, Enum):
    SMS = "SMS"
    EMAIL = "EMAIL"

    __str__ = str.__str__


DesiredDeliveryMediumOrStr: TypeAlias = Annotated[
    DesiredDeliveryMedium | str, open_enum_validator(DesiredDeliveryMedium)
]
