from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfiguredUserAuthFactor(str, Enum):
    PASSWORD = "PASSWORD"
    EMAIL_OTP = "EMAIL_OTP"
    SMS_OTP = "SMS_OTP"
    WEB_AUTHN = "WEB_AUTHN"
    SOFTWARE_TOKEN = "SOFTWARE_TOKEN"

    __str__ = str.__str__


ConfiguredUserAuthFactorOrStr: TypeAlias = Annotated[
    ConfiguredUserAuthFactor | str, open_enum_validator(ConfiguredUserAuthFactor)
]
