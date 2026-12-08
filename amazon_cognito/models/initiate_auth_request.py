from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_metadata_type import AnalyticsMetadataType, AnalyticsMetadataTypeDict
from .enums.auth_flow import AuthFlowOrStr
from .user_context_data_type import UserContextDataType, UserContextDataTypeDict


class InitiateAuthRequest(SdkBaseModel):
    auth_flow: AuthFlowOrStr = Field(alias="AuthFlow")
    """The authentication flow that you want to initiate. Each AuthFlow has linked AuthParameters that you must submit.
    The following are some example flows. USER_AUTH The entry point for choice-based authentication with passwords,
    one-time passwords, and WebAuthn authenticators. Request a preferred authentication type or review available
    authentication types. From the offered authentication types, select one in a challenge response and then
    authenticate with that method in an additional challenge response. To activate this setting, your user pool must be
    in the Essentials tier or higher. USER_SRP_AU"""

    auth_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="AuthParameters")
    """The authentication parameters. These are inputs corresponding to the AuthFlow that you're invoking. The following
    are some authentication flows and their parameters. Add a SECRET_HASH parameter if your app client has a client
    secret. Add DEVICE_KEY if you want to bypass multi-factor authentication with a remembered device. USER_AUTH
    USERNAME (required) PREFERRED_CHALLENGE. If you don't provide a value for PREFERRED_CHALLENGE, Amazon Cognito
    responds with the AvailableChallenges parameter that specifies the available sign-in methods. TARGET_ACR_VALUES. An
    optional, space-separated list of the a"""

    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client that your user wants to sign in to."""

    analytics_metadata: Optional[AnalyticsMetadataType] = Field(default=UNSET, alias="AnalyticsMetadata")
    user_context_data: Optional[UserContextDataType] = Field(default=UNSET, alias="UserContextData")
    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The optional session ID from a ConfirmSignUp API request. You can sign in a user directly from the sign-up
    process with the USER_AUTH authentication flow. When you pass the session ID to InitiateAuth, Amazon Cognito assumes
    the SMS or email message one-time verification password from ConfirmSignUp as the primary authentication factor.
    You're not required to submit this code a second time. This option is only valid for users who have confirmed their
    sign-up and are signing in for the first time within the authentication flow session duration of the session ID."""


class InitiateAuthRequestDict(TypedDict):
    auth_flow: AuthFlowOrStr
    auth_parameters: NotRequired[dict[str, str]]
    client_metadata: NotRequired[dict[str, str]]
    client_id: str
    analytics_metadata: NotRequired[AnalyticsMetadataTypeDict]
    user_context_data: NotRequired[UserContextDataTypeDict]
    session: NotRequired[str]
