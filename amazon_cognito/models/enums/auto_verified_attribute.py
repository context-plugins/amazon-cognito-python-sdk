from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoVerifiedAttribute(str, Enum):
    PHONE_NUMBER = "phone_number"
    EMAIL = "email"

    __str__ = str.__str__


AutoVerifiedAttributeOrStr: TypeAlias = Annotated[
    AutoVerifiedAttribute | str, open_enum_validator(AutoVerifiedAttribute)
]
