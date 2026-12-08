from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_metadata_type import AnalyticsMetadataType, AnalyticsMetadataTypeDict
from .enums.challenge_name_respond_to_auth_challenge_request import ChallengeNameRespondToAuthChallengeRequestOrStr
from .user_context_data_type import UserContextDataType, UserContextDataTypeDict


class RespondToAuthChallengeRequest(SdkBaseModel):
    client_id: str = Field(alias="ClientId")
    """The ID of the app client where the user is signing in."""

    challenge_name: ChallengeNameRespondToAuthChallengeRequestOrStr = Field(alias="ChallengeName")
    """The name of the challenge that you are responding to. You can't respond to an ADMIN_NO_SRP_AUTH challenge with
    this operation. Possible challenges include the following: All of the following challenges require USERNAME and,
    when the app client has a client secret, SECRET_HASH in the parameters. Include a DEVICE_KEY for device
    authentication. WEB_AUTHN: Respond to the challenge with the results of a successful authentication with a WebAuthn
    authenticator, or passkey, as CREDENTIAL. Examples of WebAuthn authenticators include biometric devices and security
    keys. PASSWORD: Respond with the user's"""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The session identifier that maintains the state of authentication requests and challenge responses. If an
    AdminInitiateAuth or AdminRespondToAuthChallenge API request results in a determination that your application must
    pass another challenge, Amazon Cognito returns a session with other challenge parameters. Send this session
    identifier, unmodified, to the next AdminRespondToAuthChallenge request."""

    challenge_responses: Optional[dict[str, str]] = Field(default=UNSET, alias="ChallengeResponses")
    """The responses to the challenge that you received in the previous request. Each challenge has its own required
    response parameters. The following examples are partial JSON request bodies that highlight challenge-response
    parameters. You must provide a SECRET_HASH parameter in all challenge responses to an app client that has a client
    secret. Include a DEVICE_KEY for device authentication. SELECT_CHALLENGE "ChallengeName": "SELECT_CHALLENGE",
    "ChallengeResponses": { "USERNAME": "[username]", "ANSWER": "[Challenge name]"} Available challenges are PASSWORD,
    PASSWORD_SRP, EMAIL_OTP, SMS_OTP, and WE"""

    analytics_metadata: Optional[AnalyticsMetadataType] = Field(default=UNSET, alias="AnalyticsMetadata")
    user_context_data: Optional[UserContextDataType] = Field(default=UNSET, alias="UserContextData")
    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""


class RespondToAuthChallengeRequestDict(TypedDict):
    client_id: str
    challenge_name: ChallengeNameRespondToAuthChallengeRequestOrStr
    session: NotRequired[str]
    challenge_responses: NotRequired[dict[str, str]]
    analytics_metadata: NotRequired[AnalyticsMetadataTypeDict]
    user_context_data: NotRequired[UserContextDataTypeDict]
    client_metadata: NotRequired[dict[str, str]]
