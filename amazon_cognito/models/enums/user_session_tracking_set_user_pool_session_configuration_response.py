from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserSessionTrackingSetUserPoolSessionConfigurationResponse(str, Enum):
    """The session tracking setting that was applied to the user pool."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


UserSessionTrackingSetUserPoolSessionConfigurationResponseOrStr: TypeAlias = Annotated[
    UserSessionTrackingSetUserPoolSessionConfigurationResponse | str,
    open_enum_validator(UserSessionTrackingSetUserPoolSessionConfigurationResponse),
]
