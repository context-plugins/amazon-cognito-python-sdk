from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FactorConfiguration(str, Enum):
    """Sets whether passkeys can be used as multi-factor authentication (MFA). When set to
    MULTI_FACTOR_WITH_USER_VERIFICATION, passkey authentication with user verification satisfies MFA requirements. When
    set to SINGLE_FACTOR or not set, passkeys are a single authentication factor. To activate this setting, your user
    pool must be in the Essentials tier or higher."""

    SINGLE_FACTOR = "SINGLE_FACTOR"
    MULTI_FACTOR_WITH_USER_VERIFICATION = "MULTI_FACTOR_WITH_USER_VERIFICATION"

    __str__ = str.__str__


FactorConfigurationOrStr: TypeAlias = Annotated[FactorConfiguration | str, open_enum_validator(FactorConfiguration)]
