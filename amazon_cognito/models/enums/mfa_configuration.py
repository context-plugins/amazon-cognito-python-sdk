from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MfaConfiguration(str, Enum):
    """Sets multi-factor authentication (MFA) to be on, off, or optional. When ON, all users must set up MFA before they
    can sign in. When OPTIONAL, your application must make a client-side determination of whether a user wants to
    register an MFA device. For user pools with adaptive authentication with threat protection, choose OPTIONAL. When
    MfaConfiguration is OPTIONAL, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito
    generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA
    factor. The CreateUserPool operation"""

    OFF = "OFF"
    ON = "ON"
    OPTIONAL = "OPTIONAL"

    __str__ = str.__str__


MfaConfigurationOrStr: TypeAlias = Annotated[MfaConfiguration | str, open_enum_validator(MfaConfiguration)]
