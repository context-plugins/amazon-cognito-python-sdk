from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SessionType(str, Enum):
    """The type of the session. Valid values are TOKEN and SSO."""

    TOKEN = "TOKEN"
    SSO = "SSO"

    __str__ = str.__str__


SessionTypeOrStr: TypeAlias = Annotated[SessionType | str, open_enum_validator(SessionType)]
