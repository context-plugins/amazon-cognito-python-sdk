from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_type import AttributeType, AttributeTypeDict


class AdminUpdateUserAttributesRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to update user attributes."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    user_attributes: list[AttributeType] = Field(alias="UserAttributes")
    """An array of name-value pairs representing user attributes. For custom attributes, you must prepend the custom:
    prefix to the attribute name. If your user pool requires verification before Amazon Cognito updates an attribute
    value that you specify in this request, Amazon Cognito doesn’t immediately update the value of that attribute. After
    your user receives and responds to a verification message to verify the new value, Amazon Cognito updates the
    attribute value. Your user can sign in and receive messages with the original attribute value until they verify the
    new value. To skip the verificati"""

    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""


class AdminUpdateUserAttributesRequestDict(TypedDict):
    user_pool_id: str
    username: str
    user_attributes: list[AttributeTypeDict]
    client_metadata: NotRequired[dict[str, str]]
