from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserSessionTrackingSetUserPoolSessionConfigurationRequest(str, Enum):
    """Specifies whether Amazon Cognito tracks sessions for users in the user pool. Set this value to ENABLED to turn on
    server-side session tracking, or DISABLED to turn it off. When you set this value to DISABLED while the user pool
    remains active, existing client-level session configurations are retained but dormant, and are reactivated when you
    enable tracking again."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


UserSessionTrackingSetUserPoolSessionConfigurationRequestOrStr: TypeAlias = Annotated[
    UserSessionTrackingSetUserPoolSessionConfigurationRequest | str,
    open_enum_validator(UserSessionTrackingSetUserPoolSessionConfigurationRequest),
]
