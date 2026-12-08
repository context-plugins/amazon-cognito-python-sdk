from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChallengeNameChallengeResponseType(str, Enum):
    """The type of challenge that your previous authentication request returned in the parameter ChallengeName, for
    example SMS_MFA."""

    PASSWORD = "Password"
    MFA = "Mfa"

    __str__ = str.__str__


ChallengeNameChallengeResponseTypeOrStr: TypeAlias = Annotated[
    ChallengeNameChallengeResponseType | str, open_enum_validator(ChallengeNameChallengeResponseType)
]
