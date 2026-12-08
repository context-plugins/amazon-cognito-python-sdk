from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_result_type import AuthenticationResultType, AuthenticationResultTypeDict
from .enums.available_challenge import AvailableChallengeOrStr
from .enums.challenge_name_variant_pivvzh import ChallengeNameVariantPivvzhOrStr


class AdminRespondToAuthChallengeResponse(SdkBaseModel):
    challenge_name: Optional[ChallengeNameVariantPivvzhOrStr] = Field(default=UNSET, alias="ChallengeName")
    """The name of the next challenge that you must respond to. Possible challenges include the following: All of the
    following challenges require USERNAME and, when the app client has a client secret, SECRET_HASH in the parameters.
    Include a DEVICE_KEY for device authentication. WEB_AUTHN: Respond to the challenge with the results of a successful
    authentication with a WebAuthn authenticator, or passkey, as CREDENTIAL. Examples of WebAuthn authenticators include
    biometric devices and security keys. PASSWORD: Respond with the user's password as PASSWORD. PASSWORD_SRP: Respond
    with the initial SRP secr"""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The session identifier that maintains the state of authentication requests and challenge responses. If an
    AdminInitiateAuth or AdminRespondToAuthChallenge API request results in a determination that your application must
    pass another challenge, Amazon Cognito returns a session with other challenge parameters. Send this session
    identifier, unmodified, to the next AdminRespondToAuthChallenge request."""

    challenge_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="ChallengeParameters")
    """The parameters that define your response to the next challenge."""

    authentication_result: Optional[AuthenticationResultType] = Field(default=UNSET, alias="AuthenticationResult")
    available_challenges: Optional[list[AvailableChallengeOrStr]] = Field(default=UNSET, alias="AvailableChallenges")
    """This response parameter lists the available authentication challenges that users can select from in choice-based
    authentication. For example, they might be able to choose between passkey authentication, a one-time password from
    an SMS message, and a traditional password."""


class AdminRespondToAuthChallengeResponseDict(TypedDict):
    challenge_name: NotRequired[ChallengeNameVariantPivvzhOrStr]
    session: NotRequired[str]
    challenge_parameters: NotRequired[dict[str, str]]
    authentication_result: NotRequired[AuthenticationResultTypeDict]
    available_challenges: NotRequired[list[AvailableChallengeOrStr]]
