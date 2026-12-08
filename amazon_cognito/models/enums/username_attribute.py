from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UsernameAttribute(str, Enum):
    PHONE_NUMBER = "phone_number"
    EMAIL = "email"

    __str__ = str.__str__


UsernameAttributeOrStr: TypeAlias = Annotated[UsernameAttribute | str, open_enum_validator(UsernameAttribute)]
