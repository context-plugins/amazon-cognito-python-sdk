from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_result_type import AuthenticationResultType, AuthenticationResultTypeDict
from .enums.available_challenge import AvailableChallengeOrStr
from .enums.challenge_name_initiate_auth_response import ChallengeNameInitiateAuthResponseOrStr


class InitiateAuthResponse(SdkBaseModel):
    challenge_name: Optional[ChallengeNameInitiateAuthResponseOrStr] = Field(default=UNSET, alias="ChallengeName")
    """The name of an additional authentication challenge that you must respond to. Possible challenges include the
    following: All of the following challenges require USERNAME and, when the app client has a client secret,
    SECRET_HASH in the parameters. Include a DEVICE_KEY for device authentication. WEB_AUTHN: Respond to the challenge
    with the results of a successful authentication with a WebAuthn authenticator, or passkey, as CREDENTIAL. Examples
    of WebAuthn authenticators include biometric devices and security keys. PASSWORD: Respond with the user's password
    as PASSWORD. PASSWORD_SRP: Respond with"""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The session identifier that links a challenge response to the initial authentication request. If the user must
    pass another challenge, Amazon Cognito returns a session ID and challenge parameters."""

    challenge_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="ChallengeParameters")
    """The required parameters of the ChallengeName challenge. All challenges require USERNAME. They also require
    SECRET_HASH if your app client has a client secret."""

    authentication_result: Optional[AuthenticationResultType] = Field(default=UNSET, alias="AuthenticationResult")
    available_challenges: Optional[list[AvailableChallengeOrStr]] = Field(default=UNSET, alias="AvailableChallenges")
    """This response parameter lists the available authentication challenges that users can select from in choice-based
    authentication. For example, they might be able to choose between passkey authentication, a one-time password from
    an SMS message, and a traditional password."""


class InitiateAuthResponseDict(TypedDict):
    challenge_name: NotRequired[ChallengeNameInitiateAuthResponseOrStr]
    session: NotRequired[str]
    challenge_parameters: NotRequired[dict[str, str]]
    authentication_result: NotRequired[AuthenticationResultTypeDict]
    available_challenges: NotRequired[list[AvailableChallengeOrStr]]
