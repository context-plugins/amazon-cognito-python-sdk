from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AliasAttribute(str, Enum):
    PHONE_NUMBER = "phone_number"
    EMAIL = "email"
    PREFERRED_USERNAME = "preferred_username"

    __str__ = str.__str__


AliasAttributeOrStr: TypeAlias = Annotated[AliasAttribute | str, open_enum_validator(AliasAttribute)]
