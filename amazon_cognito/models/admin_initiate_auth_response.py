from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_result_type import AuthenticationResultType, AuthenticationResultTypeDict
from .enums.available_challenge import AvailableChallengeOrStr
from .enums.challenge_name import ChallengeNameOrStr


class AdminInitiateAuthResponse(SdkBaseModel):
    challenge_name: Optional[ChallengeNameOrStr] = Field(default=UNSET, alias="ChallengeName")
    """The name of the challenge that you're responding to with this call. This is returned in the AdminInitiateAuth
    response if you must pass another challenge. Possible challenges include the following: All of the following
    challenges require USERNAME and, when the app client has a client secret, SECRET_HASH in the parameters. Include a
    DEVICE_KEY for device authentication. WEB_AUTHN: Respond to the challenge with the results of a successful
    authentication with a WebAuthn authenticator, or passkey, as CREDENTIAL. Examples of WebAuthn authenticators include
    biometric devices and security keys. PASSW"""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The session that must be passed to challenge-response requests. If an AdminInitiateAuth or
    AdminRespondToAuthChallenge API request results in another authentication challenge, Amazon Cognito returns a
    session ID and the parameters of the next challenge. Pass this session ID in the Session parameter of
    AdminRespondToAuthChallenge."""

    challenge_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="ChallengeParameters")
    """The parameters of an authentication challenge. Amazon Cognito returns challenge parameters as a guide to the
    responses your user or application must provide for the returned ChallengeName. Calculate responses to the challenge
    parameters and pass them in the ChallengeParameters of AdminRespondToAuthChallenge. All challenges require USERNAME
    and, when the app client has a client secret, SECRET_HASH. In SRP challenges, Amazon Cognito returns the username
    attribute in USER_ID_FOR_SRP instead of any email address, preferred username, or phone number alias that you might
    have specified in your Admin"""

    authentication_result: Optional[AuthenticationResultType] = Field(default=UNSET, alias="AuthenticationResult")
    available_challenges: Optional[list[AvailableChallengeOrStr]] = Field(default=UNSET, alias="AvailableChallenges")
    """This response parameter lists the available authentication challenges that users can select from in choice-based
    authentication. For example, they might be able to choose between passkey authentication, a one-time password from
    an SMS message, and a traditional password."""


class AdminInitiateAuthResponseDict(TypedDict):
    challenge_name: NotRequired[ChallengeNameOrStr]
    session: NotRequired[str]
    challenge_parameters: NotRequired[dict[str, str]]
    authentication_result: NotRequired[AuthenticationResultTypeDict]
    available_challenges: NotRequired[list[AvailableChallengeOrStr]]
