from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_metadata_type import AnalyticsMetadataType, AnalyticsMetadataTypeDict
from .user_context_data_type import UserContextDataType, UserContextDataTypeDict


class ConfirmForgotPasswordRequest(SdkBaseModel):
    client_id: str = Field(alias="ClientId")
    """The ID of the app client where the user wants to reset their password. This parameter is an identifier of the
    client application that users are resetting their password from, but this operation resets users' irrespective of
    the app clients they sign in to."""

    secret_hash: Optional[str] = Field(default=UNSET, alias="SecretHash")
    """A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and
    username plus the client ID in the message. For more information about SecretHash, see Computing secret hash
    values."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    confirmation_code: str = Field(alias="ConfirmationCode")
    """The confirmation code that your user pool delivered when your user requested to reset their password."""

    password: str = Field(alias="Password")
    """The new password that your user wants to set."""

    analytics_metadata: Optional[AnalyticsMetadataType] = Field(default=UNSET, alias="AnalyticsMetadata")
    user_context_data: Optional[UserContextDataType] = Field(default=UNSET, alias="UserContextData")
    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""


class ConfirmForgotPasswordRequestDict(TypedDict):
    client_id: str
    secret_hash: NotRequired[str]
    username: str
    confirmation_code: str
    password: str
    analytics_metadata: NotRequired[AnalyticsMetadataTypeDict]
    user_context_data: NotRequired[UserContextDataTypeDict]
    client_metadata: NotRequired[dict[str, str]]
