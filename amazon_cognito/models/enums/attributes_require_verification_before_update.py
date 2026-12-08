from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributesRequireVerificationBeforeUpdate(str, Enum):
    PHONE_NUMBER = "phone_number"
    EMAIL = "email"

    __str__ = str.__str__


AttributesRequireVerificationBeforeUpdateOrStr: TypeAlias = Annotated[
    AttributesRequireVerificationBeforeUpdate | str, open_enum_validator(AttributesRequireVerificationBeforeUpdate)
]
