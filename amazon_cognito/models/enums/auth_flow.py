from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthFlow(str, Enum):
    """The authentication flow that you want to initiate. Each AuthFlow has linked AuthParameters that you must submit.
    The following are some example flows. USER_AUTH The entry point for choice-based authentication with passwords,
    one-time passwords, and WebAuthn authenticators. Request a preferred authentication type or review available
    authentication types. From the offered authentication types, select one in a challenge response and then
    authenticate with that method in an additional challenge response. To activate this setting, your user pool must be
    in the Essentials tier or higher. USER_SRP_AU"""

    USER_SRP_AUTH = "USER_SRP_AUTH"
    REFRESH_TOKEN_AUTH = "REFRESH_TOKEN_AUTH"
    REFRESH_TOKEN = "REFRESH_TOKEN"
    CUSTOM_AUTH = "CUSTOM_AUTH"
    ADMIN_NO_SRP_AUTH = "ADMIN_NO_SRP_AUTH"
    USER_PASSWORD_AUTH = "USER_PASSWORD_AUTH"
    ADMIN_USER_PASSWORD_AUTH = "ADMIN_USER_PASSWORD_AUTH"
    USER_AUTH = "USER_AUTH"

    __str__ = str.__str__


AuthFlowOrStr: TypeAlias = Annotated[AuthFlow | str, open_enum_validator(AuthFlow)]
