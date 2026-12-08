from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.challenge_name_challenge_response_type import ChallengeNameChallengeResponseTypeOrStr
from .enums.challenge_response import ChallengeResponseOrStr


class ChallengeResponseType(SdkBaseModel):
    challenge_name: Optional[ChallengeNameChallengeResponseTypeOrStr] = Field(default=UNSET, alias="ChallengeName")
    """The type of challenge that your previous authentication request returned in the parameter ChallengeName, for
    example SMS_MFA."""

    challenge_response: Optional[ChallengeResponseOrStr] = Field(default=UNSET, alias="ChallengeResponse")
    """The set of key-value pairs that provides a response to the requested challenge."""


class ChallengeResponseTypeDict(TypedDict):
    challenge_name: NotRequired[ChallengeNameChallengeResponseTypeOrStr]
    challenge_response: NotRequired[ChallengeResponseOrStr]
