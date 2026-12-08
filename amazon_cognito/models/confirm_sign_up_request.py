from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_metadata_type import AnalyticsMetadataType, AnalyticsMetadataTypeDict
from .user_context_data_type import UserContextDataType, UserContextDataTypeDict


class ConfirmSignUpRequest(SdkBaseModel):
    client_id: str = Field(alias="ClientId")
    """The ID of the app client associated with the user pool."""

    secret_hash: Optional[str] = Field(default=UNSET, alias="SecretHash")
    """A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and
    username plus the client ID in the message. For more information about SecretHash, see Computing secret hash
    values."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    confirmation_code: str = Field(alias="ConfirmationCode")
    """The confirmation code that your user pool sent in response to the SignUp request."""

    force_alias_creation: Optional[bool] = Field(default=UNSET, alias="ForceAliasCreation")
    """When true, forces user confirmation despite any existing aliases. Defaults to false. A value of true migrates the
    alias from an existing user to the new user if an existing user already has the phone number or email address as an
    alias. Say, for example, that an existing user has an email attribute of bob@example.com and email is an alias in
    your user pool. If the new user also has an email of bob@example.com and your ConfirmSignUp response sets
    ForceAliasCreation to true, the new user can sign in with a username of bob@example.com and the existing user can no
    longer do so. If false and an att"""

    analytics_metadata: Optional[AnalyticsMetadataType] = Field(default=UNSET, alias="AnalyticsMetadata")
    user_context_data: Optional[UserContextDataType] = Field(default=UNSET, alias="UserContextData")
    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The optional session ID from a SignUp API request. You can sign in a user directly from the sign-up process with
    the USER_AUTH authentication flow."""


class ConfirmSignUpRequestDict(TypedDict):
    client_id: str
    secret_hash: NotRequired[str]
    username: str
    confirmation_code: str
    force_alias_creation: NotRequired[bool]
    analytics_metadata: NotRequired[AnalyticsMetadataTypeDict]
    user_context_data: NotRequired[UserContextDataTypeDict]
    client_metadata: NotRequired[dict[str, str]]
    session: NotRequired[str]
