from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_metadata_type import AnalyticsMetadataType, AnalyticsMetadataTypeDict
from .context_data_type import ContextDataType, ContextDataTypeDict
from .enums.auth_flow import AuthFlowOrStr


class AdminInitiateAuthRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where the user wants to sign in."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client where the user wants to sign in."""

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

    analytics_metadata: Optional[AnalyticsMetadataType] = Field(default=UNSET, alias="AnalyticsMetadata")
    context_data: Optional[ContextDataType] = Field(default=UNSET, alias="ContextData")
    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The optional session ID from a ConfirmSignUp API request. You can sign in a user directly from the sign-up
    process with an AuthFlow of USER_AUTH and AuthParameters of EMAIL_OTP or SMS_OTP, depending on how your user pool
    sent the confirmation-code message."""


class AdminInitiateAuthRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    auth_flow: AuthFlowOrStr
    auth_parameters: NotRequired[dict[str, str]]
    client_metadata: NotRequired[dict[str, str]]
    analytics_metadata: NotRequired[AnalyticsMetadataTypeDict]
    context_data: NotRequired[ContextDataTypeDict]
    session: NotRequired[str]
