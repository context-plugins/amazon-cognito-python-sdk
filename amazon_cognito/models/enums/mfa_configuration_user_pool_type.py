from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MfaConfigurationUserPoolType(str, Enum):
    """Can be one of the following values: OFF - MFA tokens aren't required and can't be specified during user
    registration. ON - MFA tokens are required for all user registrations. You can only specify required when you're
    initially creating a user pool. OPTIONAL - Users have the option when registering to create an MFA token."""

    OFF = "OFF"
    ON = "ON"
    OPTIONAL = "OPTIONAL"

    __str__ = str.__str__


MfaConfigurationUserPoolTypeOrStr: TypeAlias = Annotated[
    MfaConfigurationUserPoolType | str, open_enum_validator(MfaConfigurationUserPoolType)
]
