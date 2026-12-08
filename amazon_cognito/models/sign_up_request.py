from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_metadata_type import AnalyticsMetadataType, AnalyticsMetadataTypeDict
from .attribute_type import AttributeType, AttributeTypeDict
from .user_context_data_type import UserContextDataType, UserContextDataTypeDict


class SignUpRequest(SdkBaseModel):
    client_id: str = Field(alias="ClientId")
    """The ID of the app client where the user wants to sign up."""

    secret_hash: Optional[str] = Field(default=UNSET, alias="SecretHash")
    """A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and
    username plus the client ID in the message. For more information about SecretHash, see Computing secret hash
    values."""

    username: str = Field(alias="Username")
    """The username of the user that you want to sign up. The value of this parameter is typically a username, but can
    be any alias attribute in your user pool."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The user's proposed password. The password must comply with the password requirements of your user pool. Users
    can sign up without a password when your user pool supports passwordless sign-in with email or SMS OTPs. To create a
    user with no password, omit this parameter or submit a blank value. You can only create a passwordless user when
    passwordless sign-in is available."""

    user_attributes: Optional[list[AttributeType]] = Field(default=UNSET, alias="UserAttributes")
    """An array of name-value pairs representing user attributes. For custom attributes, include a custom: prefix in the
    attribute name, for example custom:department."""

    validation_data: Optional[list[AttributeType]] = Field(default=UNSET, alias="ValidationData")
    """Temporary user attributes that contribute to the outcomes of your pre sign-up Lambda trigger. This set of
    key-value pairs are for custom validation of information that you collect from your users but don't need to retain.
    Your Lambda function can analyze this additional data and act on it. Your function can automatically confirm and
    verify select users or perform external API operations like logging user attributes and validation data to Amazon
    CloudWatch Logs. For more information about the pre sign-up Lambda trigger, see Pre sign-up Lambda trigger."""

    analytics_metadata: Optional[AnalyticsMetadataType] = Field(default=UNSET, alias="AnalyticsMetadata")
    user_context_data: Optional[UserContextDataType] = Field(default=UNSET, alias="UserContextData")
    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""


class SignUpRequestDict(TypedDict):
    client_id: str
    secret_hash: NotRequired[str]
    username: str
    password: NotRequired[str]
    user_attributes: NotRequired[list[AttributeTypeDict]]
    validation_data: NotRequired[list[AttributeTypeDict]]
    analytics_metadata: NotRequired[AnalyticsMetadataTypeDict]
    user_context_data: NotRequired[UserContextDataTypeDict]
    client_metadata: NotRequired[dict[str, str]]
