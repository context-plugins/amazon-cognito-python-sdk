from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserPoolTier(str, Enum):
    """The user pool feature plan, or tier. This parameter determines the eligibility of the user pool for features like
    managed login, access-token customization, and threat protection. Defaults to ESSENTIALS."""

    LITE = "LITE"
    ESSENTIALS = "ESSENTIALS"
    PLUS = "PLUS"

    __str__ = str.__str__


UserPoolTierOrStr: TypeAlias = Annotated[UserPoolTier | str, open_enum_validator(UserPoolTier)]
