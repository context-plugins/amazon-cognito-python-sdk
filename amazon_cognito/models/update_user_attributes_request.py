from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_type import AttributeType, AttributeTypeDict


class UpdateUserAttributesRequest(SdkBaseModel):
    user_attributes: list[AttributeType] = Field(alias="UserAttributes")
    """An array of name-value pairs representing user attributes. For custom attributes, you must add a custom: prefix
    to the attribute name. If you have set an attribute to require verification before Amazon Cognito updates its value,
    this request doesn’t immediately update the value of that attribute. After your user receives and responds to a
    verification message to verify the new value, Amazon Cognito updates the attribute value. Your user can sign in and
    receive messages with the original attribute value until they verify the new value."""

    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""


class UpdateUserAttributesRequestDict(TypedDict):
    user_attributes: list[AttributeTypeDict]
    access_token: str
    client_metadata: NotRequired[dict[str, str]]
